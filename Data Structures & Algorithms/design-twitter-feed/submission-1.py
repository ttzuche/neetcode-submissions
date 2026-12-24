import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.timestamp = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.timestamp += 1
        self.tweets[userId].append((self.timestamp, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        following = self.following[userId] | {userId}
        tweets = []
        for user in following:
            for timestamp, tweet_id in self.tweets[user]:
                tweets.append((-timestamp, tweet_id))
        heapq.heapify(tweets)

        result = []
        while tweets and len(result) < 10:
            _, tweet_id = heapq.heappop(tweets)
            result.append(tweet_id)
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)