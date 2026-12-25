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
        heap = []
        for user in following:
            if self.tweets[user]:
                index = len(self.tweets[user]) - 1
                timestamp, tweet_id = self.tweets[user][index]
                heap.append((-timestamp, tweet_id, user, index))
        heapq.heapify(heap)

        result = []
        while heap and len(result) < 10:
            timestamp, tweet_id, user, index = heapq.heappop(heap)
            result.append(tweet_id)
            index -= 1
            if index >= 0:
                timestamp, tweet_id = self.tweets[user][index]
                heapq.heappush(heap, (-timestamp, tweet_id, user, index))
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)