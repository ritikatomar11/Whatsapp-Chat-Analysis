import re
import pandas as pd

def preprocess(data):
    pattern = '\d{1,2}/\d{1,2}/\d{2},\s\d{1,2}:\d{2}(?:\s|\u202F)[AP]M\s-\s'

    messages = re.split(pattern, data)[1:]
    dates = re.findall(pattern, data)

    df = pd.DataFrame({'user-message': messages, 'message_date': dates})
    df['message_date'] = pd.to_datetime(df['message_date'], format='%m/%d/%y, %I:%M %p - ')

    # for checking if there is a username in the message or not
    pattern = r'^[^:]+:\s+.+'

    df = df[df['user-message'].str.match(pattern, na=False)]

    # separate users and messages
    users = []
    messages = []
    for message in df['user-message']:
        entry = re.split('([\w\W]+?):\s', message)
        entry = [x for x in entry if x]
        users.append(entry[0])
        messages.append(entry[1])

    df['user'] = users
    df['message'] = messages

    df['year'] = df['message_date'].dt.year
    df['month'] = df['message_date'].dt.month_name()
    df['day'] = df['message_date'].dt.day
    df['hour'] = df['message_date'].dt.hour
    df['minute'] = df['message_date'].dt.minute
    df.drop(columns='user-message', inplace=True)
    df.rename(columns={'message_date': 'date'}, inplace=True)
    return df