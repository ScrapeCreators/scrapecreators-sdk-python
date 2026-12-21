"""Auto-generated ScrapeCreators API methods from openapi/openapi.json.

Do not edit manually. Run `python3 scripts/generate.py` to regenerate.
"""
from __future__ import annotations

from typing import Any, Mapping

OPERATIONS: tuple[tuple[str, str, str], ...] = (
    ('get_v1_tiktok_profile', 'GET', '/v1/tiktok/profile'),
    ('get_v1_tiktok_profile_region', 'GET', '/v1/tiktok/profile/region'),
    ('get_v1_tiktok_user_audience', 'GET', '/v1/tiktok/user/audience'),
    ('get_v1_tiktok_collection_videos', 'GET', '/v1/tiktok/collection/videos'),
    ('get_v3_tiktok_profile_videos', 'GET', '/v3/tiktok/profile/videos'),
    ('get_v2_tiktok_video', 'GET', '/v2/tiktok/video'),
    ('get_v1_tiktok_video_transcript', 'GET', '/v1/tiktok/video/transcript'),
    ('get_v1_tiktok_user_live', 'GET', '/v1/tiktok/user/live'),
    ('get_v1_tiktok_live', 'GET', '/v1/tiktok/live'),
    ('get_v1_tiktok_video_comments', 'GET', '/v1/tiktok/video/comments'),
    ('get_v1_tiktok_video_comment_replies', 'GET', '/v1/tiktok/video/comment/replies'),
    ('get_v1_tiktok_user_following', 'GET', '/v1/tiktok/user/following'),
    ('get_v1_tiktok_user_followers', 'GET', '/v1/tiktok/user/followers'),
    ('get_v1_tiktok_search_users', 'GET', '/v1/tiktok/search/users'),
    ('get_v1_tiktok_search_suggestions', 'GET', '/v1/tiktok/search/suggestions'),
    ('get_v1_tiktok_search_hashtag', 'GET', '/v1/tiktok/search/hashtag'),
    ('get_v1_tiktok_search_keyword', 'GET', '/v1/tiktok/search/keyword'),
    ('get_v1_tiktok_search_top', 'GET', '/v1/tiktok/search/top'),
    ('get_v1_tiktok_song', 'GET', '/v1/tiktok/song'),
    ('get_v1_tiktok_song_videos', 'GET', '/v1/tiktok/song/videos'),
    ('get_v1_tiktok_get_trending_feed', 'GET', '/v1/tiktok/get-trending-feed'),
    ('get_v1_tiktok_shop_search', 'GET', '/v1/tiktok/shop/search'),
    ('get_v1_tiktok_shop_products', 'GET', '/v1/tiktok/shop/products'),
    ('get_v1_tiktok_product', 'GET', '/v1/tiktok/product'),
    ('get_v1_tiktok_shop_product_reviews', 'GET', '/v1/tiktok/shop/product/reviews'),
    ('get_v1_tiktok_user_showcase', 'GET', '/v1/tiktok/user/showcase'),
    ('get_v1_instagram_profile', 'GET', '/v1/instagram/profile'),
    ('get_v1_instagram_basic_profile', 'GET', '/v1/instagram/basic-profile'),
    ('get_v2_instagram_user_posts', 'GET', '/v2/instagram/user/posts'),
    ('get_v1_instagram_user_tagged_posts', 'GET', '/v1/instagram/user/tagged-posts'),
    ('get_v1_instagram_user_reels', 'GET', '/v1/instagram/user/reels'),
    ('get_v1_instagram_post', 'GET', '/v1/instagram/post'),
    ('get_v2_instagram_media_transcript', 'GET', '/v2/instagram/media/transcript'),
    ('get_v1_instagram_search', 'GET', '/v1/instagram/search'),
    ('get_v1_instagram_search_popular', 'GET', '/v1/instagram/search/popular'),
    ('get_v1_instagram_search_hashtag', 'GET', '/v1/instagram/search/hashtag'),
    ('get_v1_instagram_search_profiles', 'GET', '/v1/instagram/search/profiles'),
    ('get_v2_instagram_reels_search', 'GET', '/v2/instagram/reels/search'),
    ('get_v1_instagram_audio_reels', 'GET', '/v1/instagram/audio/reels'),
    ('get_v1_instagram_reels_trending', 'GET', '/v1/instagram/reels/trending'),
    ('get_v2_instagram_post_comments', 'GET', '/v2/instagram/post/comments'),
    ('get_v1_instagram_post_comment_replies', 'GET', '/v1/instagram/post/comment/replies'),
    ('get_v1_instagram_user_highlights', 'GET', '/v1/instagram/user/highlights'),
    ('get_v1_instagram_user_highlight_detail', 'GET', '/v1/instagram/user/highlight/detail'),
    ('get_v1_instagram_profile_post_count', 'GET', '/v1/instagram/profile/post-count'),
    ('get_v1_instagram_user_embed', 'GET', '/v1/instagram/user/embed'),
    ('get_v1_youtube_channel', 'GET', '/v1/youtube/channel'),
    ('get_v1_youtube_channel_videos', 'GET', '/v1/youtube/channel-videos'),
    ('get_v1_youtube_channel_search', 'GET', '/v1/youtube/channel/search'),
    ('get_v1_youtube_channel_playlists', 'GET', '/v1/youtube/channel/playlists'),
    ('get_v1_youtube_channel_lives', 'GET', '/v1/youtube/channel/lives'),
    ('get_v1_youtube_channel_community_posts', 'GET', '/v1/youtube/channel/community-posts'),
    ('get_v1_youtube_channel_shorts', 'GET', '/v1/youtube/channel/shorts'),
    ('get_v1_youtube_video', 'GET', '/v1/youtube/video'),
    ('get_v1_youtube_video_transcript', 'GET', '/v1/youtube/video/transcript'),
    ('get_v1_youtube_video_sponsors', 'GET', '/v1/youtube/video/sponsors'),
    ('get_v1_youtube_search', 'GET', '/v1/youtube/search'),
    ('get_v1_youtube_search_typeahead', 'GET', '/v1/youtube/search/typeahead'),
    ('get_v1_youtube_search_hashtag', 'GET', '/v1/youtube/search/hashtag'),
    ('get_v1_youtube_video_comments', 'GET', '/v1/youtube/video/comments'),
    ('get_v1_youtube_video_comment_replies', 'GET', '/v1/youtube/video/comment/replies'),
    ('get_v1_youtube_shorts_trending', 'GET', '/v1/youtube/shorts/trending'),
    ('get_v1_youtube_playlist', 'GET', '/v1/youtube/playlist'),
    ('get_v1_youtube_community_post', 'GET', '/v1/youtube/community-post'),
    ('get_v1_rumble_search', 'GET', '/v1/rumble/search'),
    ('get_v1_rumble_channel_videos', 'GET', '/v1/rumble/channel/videos'),
    ('get_v1_rumble_video', 'GET', '/v1/rumble/video'),
    ('get_v1_rumble_video_transcript', 'GET', '/v1/rumble/video/transcript'),
    ('get_v1_rumble_video_comments', 'GET', '/v1/rumble/video/comments'),
    ('get_v1_linkedin_profile', 'GET', '/v1/linkedin/profile'),
    ('get_v1_linkedin_company', 'GET', '/v1/linkedin/company'),
    ('get_v1_linkedin_company_posts', 'GET', '/v1/linkedin/company/posts'),
    ('get_v1_linkedin_search_jobs', 'GET', '/v1/linkedin/search/jobs'),
    ('get_v1_linkedin_search_posts', 'GET', '/v1/linkedin/search/posts'),
    ('get_v1_linkedin_post', 'GET', '/v1/linkedin/post'),
    ('get_v1_linkedin_job', 'GET', '/v1/linkedin/job'),
    ('get_v1_linkedin_post_transcript', 'GET', '/v1/linkedin/post/transcript'),
    ('get_v1_facebook_profile', 'GET', '/v1/facebook/profile'),
    ('get_v1_facebook_profile_reels', 'GET', '/v1/facebook/profile/reels'),
    ('get_v1_facebook_profile_videos', 'GET', '/v1/facebook/profile/videos'),
    ('get_v1_facebook_search_videos', 'GET', '/v1/facebook/search/videos'),
    ('get_v1_facebook_profile_photos', 'GET', '/v1/facebook/profile/photos'),
    ('get_v1_facebook_profile_posts', 'GET', '/v1/facebook/profile/posts'),
    ('get_v1_facebook_profile_events', 'GET', '/v1/facebook/profile/events'),
    ('get_v1_facebook_post', 'GET', '/v1/facebook/post'),
    ('get_v1_facebook_post_transcript', 'GET', '/v1/facebook/post/transcript'),
    ('get_v1_facebook_post_comments', 'GET', '/v1/facebook/post/comments'),
    ('get_v1_facebook_post_comment_replies', 'GET', '/v1/facebook/post/comment/replies'),
    ('get_v1_facebook_group', 'GET', '/v1/facebook/group'),
    ('get_v1_facebook_group_posts', 'GET', '/v1/facebook/group/posts'),
    ('get_v1_facebook_answers', 'GET', '/v1/facebook/answers'),
    ('get_v1_github_user', 'GET', '/v1/github/user'),
    ('get_v1_github_user_repositories', 'GET', '/v1/github/user/repositories'),
    ('get_v1_github_user_pull_requests', 'GET', '/v1/github/user/pull-requests'),
    ('get_v1_github_user_activity', 'GET', '/v1/github/user/activity'),
    ('get_v1_github_user_followers', 'GET', '/v1/github/user/followers'),
    ('get_v1_github_user_following', 'GET', '/v1/github/user/following'),
    ('get_v1_github_user_contributions', 'GET', '/v1/github/user/contributions'),
    ('get_v1_github_repository', 'GET', '/v1/github/repository'),
    ('get_v1_github_trending_repositories', 'GET', '/v1/github/trending/repositories'),
    ('get_v1_github_trending_developers', 'GET', '/v1/github/trending/developers'),
    ('get_v1_facebook_marketplace_location_search', 'GET', '/v1/facebook/marketplace/location/search'),
    ('get_v1_facebook_marketplace_search', 'GET', '/v1/facebook/marketplace/search'),
    ('get_v1_facebook_marketplace_item', 'GET', '/v1/facebook/marketplace/item'),
    ('get_v1_facebook_events_search', 'GET', '/v1/facebook/events/search'),
    ('get_v1_facebook_events', 'GET', '/v1/facebook/events'),
    ('get_v1_facebook_event_details', 'GET', '/v1/facebook/event/details'),
    ('get_v1_facebook_ad_library_ad', 'GET', '/v1/facebook/adLibrary/ad'),
    ('get_v1_facebook_ad_library_ad_transcript', 'GET', '/v1/facebook/adLibrary/ad/transcript'),
    ('get_v1_facebook_ad_library_search_ads', 'GET', '/v1/facebook/adLibrary/search/ads'),
    ('post_v1_facebook_ad_library_search_ads', 'POST', '/v1/facebook/adLibrary/search/ads'),
    ('get_v1_facebook_ad_library_company_ads', 'GET', '/v1/facebook/adLibrary/company/ads'),
    ('post_v1_facebook_ad_library_company_ads', 'POST', '/v1/facebook/adLibrary/company/ads'),
    ('get_v1_facebook_ad_library_search_companies', 'GET', '/v1/facebook/adLibrary/search/companies'),
    ('get_v1_tiktok_ad_library_search', 'GET', '/v1/tiktok/ad-library/search'),
    ('get_v1_tiktok_ad_library_ad', 'GET', '/v1/tiktok/ad-library/ad'),
    ('get_v1_google_company_ads', 'GET', '/v1/google/company/ads'),
    ('get_v1_google_ad', 'GET', '/v1/google/ad'),
    ('get_v1_google_ad_library_advertisers_search', 'GET', '/v1/google/adLibrary/advertisers/search'),
    ('get_v1_linkedin_ads_search', 'GET', '/v1/linkedin/ads/search'),
    ('get_v1_linkedin_ad', 'GET', '/v1/linkedin/ad'),
    ('get_v1_twitter_search_posts', 'GET', '/v1/twitter/search/posts'),
    ('get_v1_twitter_profile', 'GET', '/v1/twitter/profile'),
    ('get_v1_twitter_user_tweets', 'GET', '/v1/twitter/user-tweets'),
    ('get_v1_twitter_tweet', 'GET', '/v1/twitter/tweet'),
    ('get_v1_twitter_tweet_transcript', 'GET', '/v1/twitter/tweet/transcript'),
    ('get_v1_twitter_community', 'GET', '/v1/twitter/community'),
    ('get_v1_twitter_community_tweets', 'GET', '/v1/twitter/community/tweets'),
    ('get_v1_reddit_profile', 'GET', '/v1/reddit/profile'),
    ('get_v1_reddit_subreddit_details', 'GET', '/v1/reddit/subreddit/details'),
    ('get_v1_reddit_subreddit', 'GET', '/v1/reddit/subreddit'),
    ('get_v1_reddit_subreddit_search', 'GET', '/v1/reddit/subreddit/search'),
    ('get_v1_reddit_post', 'GET', '/v1/reddit/post'),
    ('get_v1_reddit_post_comments', 'GET', '/v1/reddit/post/comments'),
    ('post_v1_reddit_post_comments', 'POST', '/v1/reddit/post/comments'),
    ('get_v1_reddit_post_transcript', 'GET', '/v1/reddit/post/transcript'),
    ('get_v1_reddit_search', 'GET', '/v1/reddit/search'),
    ('get_v1_truthsocial_profile', 'GET', '/v1/truthsocial/profile'),
    ('get_v1_truthsocial_user_posts', 'GET', '/v1/truthsocial/user/posts'),
    ('get_v1_truthsocial_post', 'GET', '/v1/truthsocial/post'),
    ('get_v1_threads_profile', 'GET', '/v1/threads/profile'),
    ('get_v1_threads_user_posts', 'GET', '/v1/threads/user/posts'),
    ('get_v1_threads_post', 'GET', '/v1/threads/post'),
    ('get_v1_threads_search', 'GET', '/v1/threads/search'),
    ('get_v1_threads_search_users', 'GET', '/v1/threads/search/users'),
    ('get_v1_bluesky_profile', 'GET', '/v1/bluesky/profile'),
    ('get_v1_bluesky_user_posts', 'GET', '/v1/bluesky/user/posts'),
    ('get_v1_bluesky_post', 'GET', '/v1/bluesky/post'),
    ('get_v1_pinterest_search', 'GET', '/v1/pinterest/search'),
    ('get_v1_pinterest_pin', 'GET', '/v1/pinterest/pin'),
    ('get_v1_pinterest_user_pins', 'GET', '/v1/pinterest/user/pins'),
    ('get_v1_pinterest_user_boards', 'GET', '/v1/pinterest/user/boards'),
    ('get_v1_pinterest_profile', 'GET', '/v1/pinterest/profile'),
    ('get_v1_pinterest_topic', 'GET', '/v1/pinterest/topic'),
    ('get_v1_pinterest_board', 'GET', '/v1/pinterest/board'),
    ('get_v1_google_search', 'GET', '/v1/google/search'),
    ('get_v1_twitch_profile', 'GET', '/v1/twitch/profile'),
    ('get_v1_twitch_user_videos', 'GET', '/v1/twitch/user/videos'),
    ('get_v1_twitch_user_schedule', 'GET', '/v1/twitch/user/schedule'),
    ('get_v1_twitch_clip_transcript', 'GET', '/v1/twitch/clip/transcript'),
    ('get_v1_twitch_clip', 'GET', '/v1/twitch/clip'),
    ('get_v1_apple_music_artist', 'GET', '/v1/apple-music/artist'),
    ('get_v1_apple_music_album', 'GET', '/v1/apple-music/album'),
    ('get_v1_apple_music_track', 'GET', '/v1/apple-music/track'),
    ('get_v1_apple_music_search', 'GET', '/v1/apple-music/search'),
    ('get_v1_spotify_profile', 'GET', '/v1/spotify/profile'),
    ('get_v1_spotify_artist', 'GET', '/v1/spotify/artist'),
    ('get_v1_spotify_track', 'GET', '/v1/spotify/track'),
    ('get_v1_spotify_album', 'GET', '/v1/spotify/album'),
    ('get_v1_spotify_playlist', 'GET', '/v1/spotify/playlist'),
    ('get_v1_spotify_search', 'GET', '/v1/spotify/search'),
    ('get_v1_spotify_podcast', 'GET', '/v1/spotify/podcast'),
    ('get_v1_spotify_podcast_episodes', 'GET', '/v1/spotify/podcast/episodes'),
    ('get_v1_soundcloud_artist', 'GET', '/v1/soundcloud/artist'),
    ('get_v1_soundcloud_artist_tracks', 'GET', '/v1/soundcloud/artist/tracks'),
    ('get_v1_soundcloud_track', 'GET', '/v1/soundcloud/track'),
    ('get_v1_kwai_profile', 'GET', '/v1/kwai/profile'),
    ('get_v1_kwai_user_posts', 'GET', '/v1/kwai/user/posts'),
    ('get_v1_kwai_post', 'GET', '/v1/kwai/post'),
    ('get_v1_flickr_search', 'GET', '/v1/flickr/search'),
    ('get_v1_flickr_post', 'GET', '/v1/flickr/post'),
    ('get_v1_flickr_profile', 'GET', '/v1/flickr/profile'),
    ('get_v1_flickr_user_posts', 'GET', '/v1/flickr/user/posts'),
    ('get_v1_kick_channel_follower_count', 'GET', '/v1/kick/channel/follower-count'),
    ('get_v1_kick_livestream', 'GET', '/v1/kick/livestream'),
    ('get_v1_kick_video', 'GET', '/v1/kick/video'),
    ('get_v1_kick_clip_transcript', 'GET', '/v1/kick/clip/transcript'),
    ('get_v1_kick_clip', 'GET', '/v1/kick/clip'),
    ('get_v1_snapchat_profile', 'GET', '/v1/snapchat/profile'),
    ('get_v1_snapchat_spotlight', 'GET', '/v1/snapchat/spotlight'),
    ('get_v1_snapchat_spotlight_comments', 'GET', '/v1/snapchat/spotlight/comments'),
    ('get_v1_telegram_channel', 'GET', '/v1/telegram/channel'),
    ('get_v1_telegram_channel_posts', 'GET', '/v1/telegram/channel/posts'),
    ('get_v1_telegram_post', 'GET', '/v1/telegram/post'),
    ('get_v1_cosmos_profile', 'GET', '/v1/cosmos/profile'),
    ('get_v1_cosmos_user_posts', 'GET', '/v1/cosmos/user/posts'),
    ('get_v1_cosmos_user_clusters', 'GET', '/v1/cosmos/user/clusters'),
    ('get_v1_cosmos_post', 'GET', '/v1/cosmos/post'),
    ('get_v1_cosmos_cluster', 'GET', '/v1/cosmos/cluster'),
    ('get_v1_cosmos_cluster_posts', 'GET', '/v1/cosmos/cluster/posts'),
    ('get_v1_cosmos_search', 'GET', '/v1/cosmos/search'),
    ('get_v1_find_social_profiles', 'GET', '/v1/find-social-profiles'),
    ('get_v1_find_creator_emails', 'GET', '/v1/find-creator-emails'),
    ('get_v1_detect_age_gender', 'GET', '/v1/detect-age-gender'),
    ('get_v1_linktree', 'GET', '/v1/linktree'),
    ('get_v1_komi', 'GET', '/v1/komi'),
    ('get_v1_pillar', 'GET', '/v1/pillar'),
    ('get_v1_linkbio', 'GET', '/v1/linkbio'),
    ('get_v1_amazon_shop', 'GET', '/v1/amazon/shop'),
    ('get_v1_account_credit_balance', 'GET', '/v1/account/credit-balance'),
    ('get_v1_account_get_api_usage', 'GET', '/v1/account/get-api-usage'),
    ('get_v1_account_get_daily_usage_count', 'GET', '/v1/account/get-daily-usage-count'),
    ('get_v1_account_get_most_used_routes', 'GET', '/v1/account/get-most-used-routes'),
    ('get_v1_linkme', 'GET', '/v1/linkme'),
)


class _SyncGeneratedMixin:
    request: Any
    def get_v1_tiktok_profile(
        self,
        *,
        handle: Any = None,
        user_id: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/profile - Profile"""
        _path = '/v1/tiktok/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if user_id is not None: _params['user_id'] = user_id
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_profile_region(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/profile/region - Profile Region"""
        _path = '/v1/tiktok/profile/region'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_user_audience(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/user/audience - User's Audience Demographics"""
        _path = '/v1/tiktok/user/audience'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_collection_videos(
        self,
        *,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/collection/videos - Collection Videos"""
        _path = '/v1/tiktok/collection/videos'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v3_tiktok_profile_videos(
        self,
        *,
        handle: Any = None,
        user_id: Any = None,
        sort_by: Any = None,
        region: Any = None,
        include_pinned: Any = None,
        trim: Any = None,
        max_cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v3/tiktok/profile/videos - Profile Videos"""
        _path = '/v3/tiktok/profile/videos'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if user_id is not None: _params['user_id'] = user_id
        if sort_by is not None: _params['sort_by'] = sort_by
        if region is not None: _params['region'] = region
        if include_pinned is not None: _params['include_pinned'] = include_pinned
        if trim is not None: _params['trim'] = trim
        if max_cursor is not None: _params['max_cursor'] = max_cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v2_tiktok_video(
        self,
        *,
        url: Any = None,
        region: Any = None,
        get_transcript: Any = None,
        trim: Any = None,
        download_media: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v2/tiktok/video - Video Info"""
        _path = '/v2/tiktok/video'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if region is not None: _params['region'] = region
        if get_transcript is not None: _params['get_transcript'] = get_transcript
        if trim is not None: _params['trim'] = trim
        if download_media is not None: _params['download_media'] = download_media
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_video_transcript(
        self,
        *,
        url: Any = None,
        language: Any = None,
        allow_long_transcription: Any = None,
        use_ai_as_fallback: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/video/transcript - Transcript"""
        _path = '/v1/tiktok/video/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if language is not None: _params['language'] = language
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if use_ai_as_fallback is not None: _params['use_ai_as_fallback'] = use_ai_as_fallback
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_user_live(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/user/live - Live"""
        _path = '/v1/tiktok/user/live'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_live(
        self,
        *,
        room_id: Any = None,
        user_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/live - Live Info"""
        _path = '/v1/tiktok/live'
        _params: dict[str, Any] = {}
        if room_id is not None: _params['room_id'] = room_id
        if user_id is not None: _params['user_id'] = user_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_video_comments(
        self,
        *,
        url: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/video/comments - Comments"""
        _path = '/v1/tiktok/video/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_video_comment_replies(
        self,
        *,
        comment_id: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/video/comment/replies - Comment Replies"""
        _path = '/v1/tiktok/video/comment/replies'
        _params: dict[str, Any] = {}
        if comment_id is not None: _params['comment_id'] = comment_id
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_user_following(
        self,
        *,
        handle: Any = None,
        trim: Any = None,
        min_time: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/user/following - Following"""
        _path = '/v1/tiktok/user/following'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if trim is not None: _params['trim'] = trim
        if min_time is not None: _params['min_time'] = min_time
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_user_followers(
        self,
        *,
        handle: Any = None,
        user_id: Any = None,
        trim: Any = None,
        min_time: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/user/followers - Followers"""
        _path = '/v1/tiktok/user/followers'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if user_id is not None: _params['user_id'] = user_id
        if trim is not None: _params['trim'] = trim
        if min_time is not None: _params['min_time'] = min_time
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_search_users(
        self,
        *,
        query: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/search/users - Search Users"""
        _path = '/v1/tiktok/search/users'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_search_suggestions(
        self,
        *,
        query: Any = None,
        region: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/search/suggestions - Search Suggestions"""
        _path = '/v1/tiktok/search/suggestions'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if region is not None: _params['region'] = region
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_search_hashtag(
        self,
        *,
        hashtag: Any = None,
        region: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/search/hashtag - Search by Hashtag"""
        _path = '/v1/tiktok/search/hashtag'
        _params: dict[str, Any] = {}
        if hashtag is not None: _params['hashtag'] = hashtag
        if region is not None: _params['region'] = region
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_search_keyword(
        self,
        *,
        query: Any = None,
        date_posted: Any = None,
        sort_by: Any = None,
        region: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/search/keyword - Search by Keyword"""
        _path = '/v1/tiktok/search/keyword'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if date_posted is not None: _params['date_posted'] = date_posted
        if sort_by is not None: _params['sort_by'] = sort_by
        if region is not None: _params['region'] = region
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_search_top(
        self,
        *,
        query: Any = None,
        publish_time: Any = None,
        sort_by: Any = None,
        region: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/search/top - Top Search"""
        _path = '/v1/tiktok/search/top'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if publish_time is not None: _params['publish_time'] = publish_time
        if sort_by is not None: _params['sort_by'] = sort_by
        if region is not None: _params['region'] = region
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_song(
        self,
        *,
        clip_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/song - Get Song Details"""
        _path = '/v1/tiktok/song'
        _params: dict[str, Any] = {}
        if clip_id is not None: _params['clipId'] = clip_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_song_videos(
        self,
        *,
        clip_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/song/videos - TikToks using Song"""
        _path = '/v1/tiktok/song/videos'
        _params: dict[str, Any] = {}
        if clip_id is not None: _params['clipId'] = clip_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_get_trending_feed(
        self,
        *,
        region: Any = None,
        trim: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/get-trending-feed - Trending Feed"""
        _path = '/v1/tiktok/get-trending-feed'
        _params: dict[str, Any] = {}
        if region is not None: _params['region'] = region
        if trim is not None: _params['trim'] = trim
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_shop_search(
        self,
        *,
        query: Any = None,
        region: Any = None,
        page: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/shop/search - Shop Search"""
        _path = '/v1/tiktok/shop/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if region is not None: _params['region'] = region
        if page is not None: _params['page'] = page
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_shop_products(
        self,
        *,
        url: Any = None,
        sort_by: Any = None,
        region: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/shop/products - Shop Products"""
        _path = '/v1/tiktok/shop/products'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if sort_by is not None: _params['sort_by'] = sort_by
        if region is not None: _params['region'] = region
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_product(
        self,
        *,
        url: Any = None,
        region: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/product - Product Details"""
        _path = '/v1/tiktok/product'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if region is not None: _params['region'] = region
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_shop_product_reviews(
        self,
        *,
        url: Any = None,
        product_id: Any = None,
        region: Any = None,
        page: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/shop/product/reviews - Product Reviews"""
        _path = '/v1/tiktok/shop/product/reviews'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if product_id is not None: _params['product_id'] = product_id
        if region is not None: _params['region'] = region
        if page is not None: _params['page'] = page
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_user_showcase(
        self,
        *,
        handle: Any = None,
        region: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/user/showcase - User Showcase"""
        _path = '/v1/tiktok/user/showcase'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if region is not None: _params['region'] = region
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_profile(
        self,
        *,
        handle: Any = None,
        region: Any = None,
        trim: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/profile - Profile"""
        _path = '/v1/instagram/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if region is not None: _params['region'] = region
        if trim is not None: _params['trim'] = trim
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_basic_profile(
        self,
        *,
        user_id: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/basic-profile - Basic Profile"""
        _path = '/v1/instagram/basic-profile'
        _params: dict[str, Any] = {}
        if user_id is not None: _params['userId'] = user_id
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v2_instagram_user_posts(
        self,
        *,
        handle: Any = None,
        region: Any = None,
        require_play_counts: Any = None,
        trim: Any = None,
        next_max_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v2/instagram/user/posts - Posts"""
        _path = '/v2/instagram/user/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if region is not None: _params['region'] = region
        if require_play_counts is not None: _params['require_play_counts'] = require_play_counts
        if trim is not None: _params['trim'] = trim
        if next_max_id is not None: _params['next_max_id'] = next_max_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_user_tagged_posts(
        self,
        *,
        user_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/user/tagged-posts - User Tagged Posts"""
        _path = '/v1/instagram/user/tagged-posts'
        _params: dict[str, Any] = {}
        if user_id is not None: _params['user_id'] = user_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_user_reels(
        self,
        *,
        user_id: Any = None,
        handle: Any = None,
        region: Any = None,
        require_play_counts: Any = None,
        trim: Any = None,
        max_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/user/reels - Reels"""
        _path = '/v1/instagram/user/reels'
        _params: dict[str, Any] = {}
        if user_id is not None: _params['user_id'] = user_id
        if handle is not None: _params['handle'] = handle
        if region is not None: _params['region'] = region
        if require_play_counts is not None: _params['require_play_counts'] = require_play_counts
        if trim is not None: _params['trim'] = trim
        if max_id is not None: _params['max_id'] = max_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_post(
        self,
        *,
        url: Any = None,
        region: Any = None,
        trim: Any = None,
        download_media: Any = None,
        include_play_count: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/post - Post/Reel Info"""
        _path = '/v1/instagram/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if region is not None: _params['region'] = region
        if trim is not None: _params['trim'] = trim
        if download_media is not None: _params['download_media'] = download_media
        if include_play_count is not None: _params['include_play_count'] = include_play_count
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v2_instagram_media_transcript(
        self,
        *,
        url: Any = None,
        allow_long_transcription: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v2/instagram/media/transcript - Transcript"""
        _path = '/v2/instagram/media/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_search(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/search - Search Instagram"""
        _path = '/v1/instagram/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_search_popular(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/search/popular - Popular Search"""
        _path = '/v1/instagram/search/popular'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_search_hashtag(
        self,
        *,
        hashtag: Any = None,
        language: Any = None,
        region: Any = None,
        date_posted: Any = None,
        media_type: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/search/hashtag - Search Hashtag Posts"""
        _path = '/v1/instagram/search/hashtag'
        _params: dict[str, Any] = {}
        if hashtag is not None: _params['hashtag'] = hashtag
        if language is not None: _params['language'] = language
        if region is not None: _params['region'] = region
        if date_posted is not None: _params['date_posted'] = date_posted
        if media_type is not None: _params['media_type'] = media_type
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_search_profiles(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/search/profiles - Search Instagram Profiles"""
        _path = '/v1/instagram/search/profiles'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v2_instagram_reels_search(
        self,
        *,
        query: Any = None,
        language: Any = None,
        region: Any = None,
        date_posted: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        page: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v2/instagram/reels/search - Search Reels"""
        _path = '/v2/instagram/reels/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if language is not None: _params['language'] = language
        if region is not None: _params['region'] = region
        if date_posted is not None: _params['date_posted'] = date_posted
        if start_date is not None: _params['start_date'] = start_date
        if end_date is not None: _params['end_date'] = end_date
        if page is not None: _params['page'] = page
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_audio_reels(
        self,
        *,
        audio_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/audio/reels - Get Reels By Audio Id"""
        _path = '/v1/instagram/audio/reels'
        _params: dict[str, Any] = {}
        if audio_id is not None: _params['audio_id'] = audio_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_reels_trending(
        self,
        *,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/reels/trending - Trending Reels"""
        _path = '/v1/instagram/reels/trending'
        _params: dict[str, Any] = {}
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v2_instagram_post_comments(
        self,
        *,
        url: Any = None,
        include_replies: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v2/instagram/post/comments - Comments"""
        _path = '/v2/instagram/post/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if include_replies is not None: _params['include_replies'] = include_replies
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_post_comment_replies(
        self,
        *,
        url: Any = None,
        comment_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/post/comment/replies - Comment Replies"""
        _path = '/v1/instagram/post/comment/replies'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if comment_id is not None: _params['comment_id'] = comment_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_user_highlights(
        self,
        *,
        user_id: Any = None,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/user/highlights - Story Highlights"""
        _path = '/v1/instagram/user/highlights'
        _params: dict[str, Any] = {}
        if user_id is not None: _params['user_id'] = user_id
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_user_highlight_detail(
        self,
        *,
        id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/user/highlight/detail - Highlights Details"""
        _path = '/v1/instagram/user/highlight/detail'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_profile_post_count(
        self,
        *,
        handle: Any = None,
        allow_estimated: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/profile/post-count - Profile Post Count"""
        _path = '/v1/instagram/profile/post-count'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if allow_estimated is not None: _params['allow_estimated'] = allow_estimated
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_instagram_user_embed(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/user/embed - Embed HTML"""
        _path = '/v1/instagram/user/embed'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_channel(
        self,
        *,
        channel_id: Any = None,
        handle: Any = None,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel - Channel Details"""
        _path = '/v1/youtube/channel'
        _params: dict[str, Any] = {}
        if channel_id is not None: _params['channelId'] = channel_id
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_channel_videos(
        self,
        *,
        channel_id: Any = None,
        handle: Any = None,
        sort: Any = None,
        include_extras: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel-videos - Channel Videos"""
        _path = '/v1/youtube/channel-videos'
        _params: dict[str, Any] = {}
        if channel_id is not None: _params['channelId'] = channel_id
        if handle is not None: _params['handle'] = handle
        if sort is not None: _params['sort'] = sort
        if include_extras is not None: _params['includeExtras'] = include_extras
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_channel_search(
        self,
        *,
        handle: Any = None,
        query: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel/search - Channel Search"""
        _path = '/v1/youtube/channel/search'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if query is not None: _params['query'] = query
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_channel_playlists(
        self,
        *,
        channel_id: Any = None,
        handle: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel/playlists - Channel Playlists"""
        _path = '/v1/youtube/channel/playlists'
        _params: dict[str, Any] = {}
        if channel_id is not None: _params['channelId'] = channel_id
        if handle is not None: _params['handle'] = handle
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_channel_lives(
        self,
        *,
        channel_id: Any = None,
        handle: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel/lives - Channel Lives"""
        _path = '/v1/youtube/channel/lives'
        _params: dict[str, Any] = {}
        if channel_id is not None: _params['channelId'] = channel_id
        if handle is not None: _params['handle'] = handle
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_channel_community_posts(
        self,
        *,
        channel_id: Any = None,
        handle: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel/community-posts - Channel Community Posts"""
        _path = '/v1/youtube/channel/community-posts'
        _params: dict[str, Any] = {}
        if channel_id is not None: _params['channelId'] = channel_id
        if handle is not None: _params['handle'] = handle
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_channel_shorts(
        self,
        *,
        handle: Any = None,
        channel_id: Any = None,
        sort: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel/shorts - Channel Shorts"""
        _path = '/v1/youtube/channel/shorts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if channel_id is not None: _params['channelId'] = channel_id
        if sort is not None: _params['sort'] = sort
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_video(
        self,
        *,
        url: Any = None,
        language: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/video - Video/Short Details"""
        _path = '/v1/youtube/video'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if language is not None: _params['language'] = language
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_video_transcript(
        self,
        *,
        url: Any = None,
        language: Any = None,
        original_audio: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/video/transcript - Transcript"""
        _path = '/v1/youtube/video/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if language is not None: _params['language'] = language
        if original_audio is not None: _params['original_audio'] = original_audio
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_video_sponsors(
        self,
        *,
        url: Any = None,
        language: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/video/sponsors - Video Sponsors"""
        _path = '/v1/youtube/video/sponsors'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if language is not None: _params['language'] = language
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_search(
        self,
        *,
        query: Any = None,
        upload_date: Any = None,
        sort_by: Any = None,
        type: Any = None,
        duration: Any = None,
        region: Any = None,
        include_extras: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/search - Search"""
        _path = '/v1/youtube/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if upload_date is not None: _params['uploadDate'] = upload_date
        if sort_by is not None: _params['sortBy'] = sort_by
        if type is not None: _params['type'] = type
        if duration is not None: _params['duration'] = duration
        if region is not None: _params['region'] = region
        if include_extras is not None: _params['includeExtras'] = include_extras
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_search_typeahead(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/search/typeahead - Search Typeahead"""
        _path = '/v1/youtube/search/typeahead'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_search_hashtag(
        self,
        *,
        hashtag: Any = None,
        type: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/search/hashtag - Search by Hashtag"""
        _path = '/v1/youtube/search/hashtag'
        _params: dict[str, Any] = {}
        if hashtag is not None: _params['hashtag'] = hashtag
        if type is not None: _params['type'] = type
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_video_comments(
        self,
        *,
        url: Any = None,
        order: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/video/comments - Comments"""
        _path = '/v1/youtube/video/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if order is not None: _params['order'] = order
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_video_comment_replies(
        self,
        *,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/video/comment/replies - Comment Replies"""
        _path = '/v1/youtube/video/comment/replies'
        _params: dict[str, Any] = {}
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_shorts_trending(
        self,
        *,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/shorts/trending - Trending Shorts"""
        _path = '/v1/youtube/shorts/trending'
        _params: dict[str, Any] = {}
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_playlist(
        self,
        *,
        playlist_id: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/playlist - Playlist"""
        _path = '/v1/youtube/playlist'
        _params: dict[str, Any] = {}
        if playlist_id is not None: _params['playlist_id'] = playlist_id
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_youtube_community_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/community-post - Community Post Details"""
        _path = '/v1/youtube/community-post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_rumble_search(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/rumble/search - Search"""
        _path = '/v1/rumble/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_rumble_channel_videos(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/rumble/channel/videos - Channel Videos"""
        _path = '/v1/rumble/channel/videos'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_rumble_video(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/rumble/video - Video"""
        _path = '/v1/rumble/video'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_rumble_video_transcript(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/rumble/video/transcript - Transcript"""
        _path = '/v1/rumble/video/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_rumble_video_comments(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/rumble/video/comments - Comments"""
        _path = '/v1/rumble/video/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linkedin_profile(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/profile - Person's Profile"""
        _path = '/v1/linkedin/profile'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linkedin_company(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/company - Company Page"""
        _path = '/v1/linkedin/company'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linkedin_company_posts(
        self,
        *,
        url: Any = None,
        page: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/company/posts - Company Posts"""
        _path = '/v1/linkedin/company/posts'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if page is not None: _params['page'] = page
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linkedin_search_jobs(
        self,
        *,
        query: Any = None,
        location: Any = None,
        date_posted: Any = None,
        company_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/search/jobs - Search Jobs"""
        _path = '/v1/linkedin/search/jobs'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if location is not None: _params['location'] = location
        if date_posted is not None: _params['date_posted'] = date_posted
        if company_id is not None: _params['company_id'] = company_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linkedin_search_posts(
        self,
        *,
        query: Any = None,
        date_posted: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/search/posts - Search Posts"""
        _path = '/v1/linkedin/search/posts'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if date_posted is not None: _params['date_posted'] = date_posted
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linkedin_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/post - Post"""
        _path = '/v1/linkedin/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linkedin_job(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/job - Job Details"""
        _path = '/v1/linkedin/job'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linkedin_post_transcript(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/post/transcript - Post Transcript"""
        _path = '/v1/linkedin/post/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_profile(
        self,
        *,
        url: Any = None,
        get_business_hours: Any = None,
        include_gated_profile: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/profile - Profile"""
        _path = '/v1/facebook/profile'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if get_business_hours is not None: _params['get_business_hours'] = get_business_hours
        if include_gated_profile is not None: _params['include_gated_profile'] = include_gated_profile
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_profile_reels(
        self,
        *,
        url: Any = None,
        next_page_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/profile/reels - Profile Reels"""
        _path = '/v1/facebook/profile/reels'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if next_page_id is not None: _params['next_page_id'] = next_page_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_profile_videos(
        self,
        *,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/profile/videos - Profile Videos"""
        _path = '/v1/facebook/profile/videos'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_search_videos(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/search/videos - Search Videos"""
        _path = '/v1/facebook/search/videos'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_profile_photos(
        self,
        *,
        url: Any = None,
        next_page_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/profile/photos - Profile Photos"""
        _path = '/v1/facebook/profile/photos'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if next_page_id is not None: _params['next_page_id'] = next_page_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_profile_posts(
        self,
        *,
        url: Any = None,
        page_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/profile/posts - Profile Posts"""
        _path = '/v1/facebook/profile/posts'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if page_id is not None: _params['pageId'] = page_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_profile_events(
        self,
        *,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/profile/events - Profile Events"""
        _path = '/v1/facebook/profile/events'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_post(
        self,
        *,
        url: Any = None,
        allow_long_transcription: Any = None,
        get_transcript: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/post - Post"""
        _path = '/v1/facebook/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if get_transcript is not None: _params['get_transcript'] = get_transcript
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_post_transcript(
        self,
        *,
        url: Any = None,
        allow_long_transcription: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/post/transcript - Transcript"""
        _path = '/v1/facebook/post/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_post_comments(
        self,
        *,
        url: Any = None,
        feedback_id: Any = None,
        sort: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/post/comments - Comments"""
        _path = '/v1/facebook/post/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if feedback_id is not None: _params['feedback_id'] = feedback_id
        if sort is not None: _params['sort'] = sort
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_post_comment_replies(
        self,
        *,
        feedback_id: Any = None,
        expansion_token: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/post/comment/replies - Comment Replies"""
        _path = '/v1/facebook/post/comment/replies'
        _params: dict[str, Any] = {}
        if feedback_id is not None: _params['feedback_id'] = feedback_id
        if expansion_token is not None: _params['expansion_token'] = expansion_token
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_group(
        self,
        *,
        url: Any = None,
        group_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/group - Facebook Group Info"""
        _path = '/v1/facebook/group'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if group_id is not None: _params['group_id'] = group_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_group_posts(
        self,
        *,
        url: Any = None,
        group_id: Any = None,
        sort_by: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/group/posts - Facebook Group Posts"""
        _path = '/v1/facebook/group/posts'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if group_id is not None: _params['group_id'] = group_id
        if sort_by is not None: _params['sort_by'] = sort_by
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_answers(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/answers - Facebook Answers"""
        _path = '/v1/facebook/answers'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_github_user(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user - User"""
        _path = '/v1/github/user'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_github_user_repositories(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        type: Any = None,
        sort: Any = None,
        direction: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user/repositories - Repositories"""
        _path = '/v1/github/user/repositories'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if type is not None: _params['type'] = type
        if sort is not None: _params['sort'] = sort
        if direction is not None: _params['direction'] = direction
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_github_user_pull_requests(
        self,
        *,
        handle: Any = None,
        since: Any = None,
        until: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user/pull-requests - Pull Requests"""
        _path = '/v1/github/user/pull-requests'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if since is not None: _params['since'] = since
        if until is not None: _params['until'] = until
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_github_user_activity(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        year: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user/activity - Activity"""
        _path = '/v1/github/user/activity'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if year is not None: _params['year'] = year
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_github_user_followers(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user/followers - Followers"""
        _path = '/v1/github/user/followers'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_github_user_following(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user/following - Following"""
        _path = '/v1/github/user/following'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_github_user_contributions(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        year: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user/contributions - Contributions"""
        _path = '/v1/github/user/contributions'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if year is not None: _params['year'] = year
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_github_repository(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/repository - Repository"""
        _path = '/v1/github/repository'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_github_trending_repositories(
        self,
        *,
        language: Any = None,
        since: Any = None,
        spoken_language_code: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/trending/repositories - Trending Repositories"""
        _path = '/v1/github/trending/repositories'
        _params: dict[str, Any] = {}
        if language is not None: _params['language'] = language
        if since is not None: _params['since'] = since
        if spoken_language_code is not None: _params['spoken_language_code'] = spoken_language_code
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_github_trending_developers(
        self,
        *,
        language: Any = None,
        since: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/trending/developers - Trending Developers"""
        _path = '/v1/github/trending/developers'
        _params: dict[str, Any] = {}
        if language is not None: _params['language'] = language
        if since is not None: _params['since'] = since
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_marketplace_location_search(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/marketplace/location/search - Marketplace Location Search"""
        _path = '/v1/facebook/marketplace/location/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_marketplace_search(
        self,
        *,
        query: Any = None,
        lat: Any = None,
        lng: Any = None,
        category_id: Any = None,
        radius_km: Any = None,
        min_price: Any = None,
        max_price: Any = None,
        sort_by: Any = None,
        delivery_method: Any = None,
        condition: Any = None,
        date_listed: Any = None,
        availability: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/marketplace/search - Marketplace Search"""
        _path = '/v1/facebook/marketplace/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if lat is not None: _params['lat'] = lat
        if lng is not None: _params['lng'] = lng
        if category_id is not None: _params['category_id'] = category_id
        if radius_km is not None: _params['radius_km'] = radius_km
        if min_price is not None: _params['min_price'] = min_price
        if max_price is not None: _params['max_price'] = max_price
        if sort_by is not None: _params['sort_by'] = sort_by
        if delivery_method is not None: _params['delivery_method'] = delivery_method
        if condition is not None: _params['condition'] = condition
        if date_listed is not None: _params['date_listed'] = date_listed
        if availability is not None: _params['availability'] = availability
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_marketplace_item(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/marketplace/item - Marketplace Item"""
        _path = '/v1/facebook/marketplace/item'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_events_search(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/events/search - Search Events"""
        _path = '/v1/facebook/events/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_events(
        self,
        *,
        url: Any = None,
        time: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/events - Events"""
        _path = '/v1/facebook/events'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if time is not None: _params['time'] = time
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_event_details(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/event/details - Event Details"""
        _path = '/v1/facebook/event/details'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_ad_library_ad(
        self,
        *,
        id: Any = None,
        url: Any = None,
        allow_long_transcription: Any = None,
        get_transcript: Any = None,
        trim: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/adLibrary/ad - Ad Details"""
        _path = '/v1/facebook/adLibrary/ad'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if get_transcript is not None: _params['get_transcript'] = get_transcript
        if trim is not None: _params['trim'] = trim
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_ad_library_ad_transcript(
        self,
        *,
        id: Any = None,
        url: Any = None,
        allow_long_transcription: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/adLibrary/ad/transcript - Ad Transcript"""
        _path = '/v1/facebook/adLibrary/ad/transcript'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_facebook_ad_library_search_ads(
        self,
        *,
        query: Any = None,
        sort_by: Any = None,
        search_type: Any = None,
        ad_type: Any = None,
        country: Any = None,
        language: Any = None,
        status: Any = None,
        media_type: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/adLibrary/search/ads - Search"""
        _path = '/v1/facebook/adLibrary/search/ads'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if sort_by is not None: _params['sort_by'] = sort_by
        if search_type is not None: _params['search_type'] = search_type
        if ad_type is not None: _params['ad_type'] = ad_type
        if country is not None: _params['country'] = country
        if language is not None: _params['language'] = language
        if status is not None: _params['status'] = status
        if media_type is not None: _params['media_type'] = media_type
        if start_date is not None: _params['start_date'] = start_date
        if end_date is not None: _params['end_date'] = end_date
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def post_v1_facebook_ad_library_search_ads(
        self,
        *,
        query: Any = None,
        sort_by: Any = None,
        search_type: Any = None,
        ad_type: Any = None,
        country: Any = None,
        language: Any = None,
        status: Any = None,
        media_type: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """POST /v1/facebook/adLibrary/search/ads - Search"""
        _path = '/v1/facebook/adLibrary/search/ads'
        _body: dict[str, Any] = {}
        if query is not None: _body['query'] = query
        if sort_by is not None: _body['sort_by'] = sort_by
        if search_type is not None: _body['search_type'] = search_type
        if ad_type is not None: _body['ad_type'] = ad_type
        if country is not None: _body['country'] = country
        if language is not None: _body['language'] = language
        if status is not None: _body['status'] = status
        if media_type is not None: _body['media_type'] = media_type
        if start_date is not None: _body['start_date'] = start_date
        if end_date is not None: _body['end_date'] = end_date
        if trim is not None: _body['trim'] = trim
        if cursor is not None: _body['cursor'] = cursor
        if extra_params: _body.update({k: v for k, v in extra_params.items() if v is not None})
        _params: dict[str, Any] = {}
        return self.request('POST', _path, params=_params or None, json_body=_body or None, timeout=timeout, headers=headers)

    def get_v1_facebook_ad_library_company_ads(
        self,
        *,
        page_id: Any = None,
        company_name: Any = None,
        country: Any = None,
        status: Any = None,
        media_type: Any = None,
        language: Any = None,
        sort_by: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/adLibrary/company/ads - Company Ads"""
        _path = '/v1/facebook/adLibrary/company/ads'
        _params: dict[str, Any] = {}
        if page_id is not None: _params['pageId'] = page_id
        if company_name is not None: _params['companyName'] = company_name
        if country is not None: _params['country'] = country
        if status is not None: _params['status'] = status
        if media_type is not None: _params['media_type'] = media_type
        if language is not None: _params['language'] = language
        if sort_by is not None: _params['sort_by'] = sort_by
        if start_date is not None: _params['start_date'] = start_date
        if end_date is not None: _params['end_date'] = end_date
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def post_v1_facebook_ad_library_company_ads(
        self,
        *,
        page_id: Any = None,
        company_name: Any = None,
        country: Any = None,
        status: Any = None,
        media_type: Any = None,
        language: Any = None,
        sort_by: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """POST /v1/facebook/adLibrary/company/ads - Company Ads"""
        _path = '/v1/facebook/adLibrary/company/ads'
        _body: dict[str, Any] = {}
        if page_id is not None: _body['pageId'] = page_id
        if company_name is not None: _body['companyName'] = company_name
        if country is not None: _body['country'] = country
        if status is not None: _body['status'] = status
        if media_type is not None: _body['media_type'] = media_type
        if language is not None: _body['language'] = language
        if sort_by is not None: _body['sort_by'] = sort_by
        if start_date is not None: _body['start_date'] = start_date
        if end_date is not None: _body['end_date'] = end_date
        if trim is not None: _body['trim'] = trim
        if cursor is not None: _body['cursor'] = cursor
        if extra_params: _body.update({k: v for k, v in extra_params.items() if v is not None})
        _params: dict[str, Any] = {}
        return self.request('POST', _path, params=_params or None, json_body=_body or None, timeout=timeout, headers=headers)

    def get_v1_facebook_ad_library_search_companies(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/adLibrary/search/companies - Search for Companies"""
        _path = '/v1/facebook/adLibrary/search/companies'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_ad_library_search(
        self,
        *,
        query: Any = None,
        advertiser_name: Any = None,
        adv_biz_ids: Any = None,
        start_time: Any = None,
        end_time: Any = None,
        region: Any = None,
        sort: Any = None,
        keyword_only: Any = None,
        ad_type: Any = None,
        ad_status: Any = None,
        ages: Any = None,
        ad_reach: Any = None,
        gender: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/ad-library/search - Ad Library Search"""
        _path = '/v1/tiktok/ad-library/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if advertiser_name is not None: _params['advertiser_name'] = advertiser_name
        if adv_biz_ids is not None: _params['adv_biz_ids'] = adv_biz_ids
        if start_time is not None: _params['start_time'] = start_time
        if end_time is not None: _params['end_time'] = end_time
        if region is not None: _params['region'] = region
        if sort is not None: _params['sort'] = sort
        if keyword_only is not None: _params['keyword_only'] = keyword_only
        if ad_type is not None: _params['ad_type'] = ad_type
        if ad_status is not None: _params['ad_status'] = ad_status
        if ages is not None: _params['ages'] = ages
        if ad_reach is not None: _params['ad_reach'] = ad_reach
        if gender is not None: _params['gender'] = gender
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_tiktok_ad_library_ad(
        self,
        *,
        ad_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/ad-library/ad - Ad Library Ad"""
        _path = '/v1/tiktok/ad-library/ad'
        _params: dict[str, Any] = {}
        if ad_id is not None: _params['ad_id'] = ad_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_google_company_ads(
        self,
        *,
        domain: Any = None,
        advertiser_id: Any = None,
        topic: Any = None,
        region: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        platform: Any = None,
        format: Any = None,
        get_ad_details: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/google/company/ads - Company Ads"""
        _path = '/v1/google/company/ads'
        _params: dict[str, Any] = {}
        if domain is not None: _params['domain'] = domain
        if advertiser_id is not None: _params['advertiser_id'] = advertiser_id
        if topic is not None: _params['topic'] = topic
        if region is not None: _params['region'] = region
        if start_date is not None: _params['start_date'] = start_date
        if end_date is not None: _params['end_date'] = end_date
        if platform is not None: _params['platform'] = platform
        if format is not None: _params['format'] = format
        if get_ad_details is not None: _params['get_ad_details'] = get_ad_details
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_google_ad(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/google/ad - Ad Details"""
        _path = '/v1/google/ad'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_google_ad_library_advertisers_search(
        self,
        *,
        query: Any = None,
        region: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/google/adLibrary/advertisers/search - Advertiser Search"""
        _path = '/v1/google/adLibrary/advertisers/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if region is not None: _params['region'] = region
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linkedin_ads_search(
        self,
        *,
        company: Any = None,
        keyword: Any = None,
        company_id: Any = None,
        countries: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        pagination_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/ads/search - Search Ads"""
        _path = '/v1/linkedin/ads/search'
        _params: dict[str, Any] = {}
        if company is not None: _params['company'] = company
        if keyword is not None: _params['keyword'] = keyword
        if company_id is not None: _params['companyId'] = company_id
        if countries is not None: _params['countries'] = countries
        if start_date is not None: _params['startDate'] = start_date
        if end_date is not None: _params['endDate'] = end_date
        if pagination_token is not None: _params['paginationToken'] = pagination_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linkedin_ad(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/ad - Ad Details"""
        _path = '/v1/linkedin/ad'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_twitter_search_posts(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/search/posts - Search Posts"""
        _path = '/v1/twitter/search/posts'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_twitter_profile(
        self,
        *,
        handle: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/profile - Profile"""
        _path = '/v1/twitter/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_twitter_user_tweets(
        self,
        *,
        handle: Any = None,
        trim: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/user-tweets - User Tweets"""
        _path = '/v1/twitter/user-tweets'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if trim is not None: _params['trim'] = trim
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_twitter_tweet(
        self,
        *,
        url: Any = None,
        trim: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/tweet - Tweet Details"""
        _path = '/v1/twitter/tweet'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if trim is not None: _params['trim'] = trim
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_twitter_tweet_transcript(
        self,
        *,
        url: Any = None,
        allow_long_transcription: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/tweet/transcript - Transcript"""
        _path = '/v1/twitter/tweet/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_twitter_community(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/community - Community"""
        _path = '/v1/twitter/community'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_twitter_community_tweets(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/community/tweets - Community Tweets"""
        _path = '/v1/twitter/community/tweets'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_reddit_profile(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/profile - Profile"""
        _path = '/v1/reddit/profile'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_reddit_subreddit_details(
        self,
        *,
        subreddit: Any = None,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/subreddit/details - Subreddit Details"""
        _path = '/v1/reddit/subreddit/details'
        _params: dict[str, Any] = {}
        if subreddit is not None: _params['subreddit'] = subreddit
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_reddit_subreddit(
        self,
        *,
        subreddit: Any = None,
        timeframe: Any = None,
        sort: Any = None,
        trim: Any = None,
        cache_max_age: Any = None,
        after: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/subreddit - Subreddit Posts"""
        _path = '/v1/reddit/subreddit'
        _params: dict[str, Any] = {}
        if subreddit is not None: _params['subreddit'] = subreddit
        if timeframe is not None: _params['timeframe'] = timeframe
        if sort is not None: _params['sort'] = sort
        if trim is not None: _params['trim'] = trim
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if after is not None: _params['after'] = after
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_reddit_subreddit_search(
        self,
        *,
        subreddit: Any = None,
        query: Any = None,
        sort: Any = None,
        timeframe: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/subreddit/search - Subreddit Search"""
        _path = '/v1/reddit/subreddit/search'
        _params: dict[str, Any] = {}
        if subreddit is not None: _params['subreddit'] = subreddit
        if query is not None: _params['query'] = query
        if sort is not None: _params['sort'] = sort
        if timeframe is not None: _params['timeframe'] = timeframe
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_reddit_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/post - Post"""
        _path = '/v1/reddit/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_reddit_post_comments(
        self,
        *,
        url: Any = None,
        sort: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/post/comments - Post Comments"""
        _path = '/v1/reddit/post/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if sort is not None: _params['sort'] = sort
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def post_v1_reddit_post_comments(
        self,
        *,
        url: Any = None,
        sort: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """POST /v1/reddit/post/comments - Post Comments"""
        _path = '/v1/reddit/post/comments'
        _body: dict[str, Any] = {}
        if url is not None: _body['url'] = url
        if sort is not None: _body['sort'] = sort
        if trim is not None: _body['trim'] = trim
        if cursor is not None: _body['cursor'] = cursor
        if extra_params: _body.update({k: v for k, v in extra_params.items() if v is not None})
        _params: dict[str, Any] = {}
        return self.request('POST', _path, params=_params or None, json_body=_body or None, timeout=timeout, headers=headers)

    def get_v1_reddit_post_transcript(
        self,
        *,
        url: Any = None,
        language: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/post/transcript - Post Transcript"""
        _path = '/v1/reddit/post/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if language is not None: _params['language'] = language
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_reddit_search(
        self,
        *,
        query: Any = None,
        filter: Any = None,
        sort: Any = None,
        timeframe: Any = None,
        trim: Any = None,
        after: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/search - Search"""
        _path = '/v1/reddit/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if filter is not None: _params['filter'] = filter
        if sort is not None: _params['sort'] = sort
        if timeframe is not None: _params['timeframe'] = timeframe
        if trim is not None: _params['trim'] = trim
        if after is not None: _params['after'] = after
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_truthsocial_profile(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/truthsocial/profile - Profile"""
        _path = '/v1/truthsocial/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_truthsocial_user_posts(
        self,
        *,
        handle: Any = None,
        user_id: Any = None,
        trim: Any = None,
        next_max_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/truthsocial/user/posts - User Posts"""
        _path = '/v1/truthsocial/user/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if user_id is not None: _params['user_id'] = user_id
        if trim is not None: _params['trim'] = trim
        if next_max_id is not None: _params['next_max_id'] = next_max_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_truthsocial_post(
        self,
        *,
        url: Any = None,
        download_media: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/truthsocial/post - Post"""
        _path = '/v1/truthsocial/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if download_media is not None: _params['download_media'] = download_media
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_threads_profile(
        self,
        *,
        handle: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/threads/profile - Profile"""
        _path = '/v1/threads/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_threads_user_posts(
        self,
        *,
        handle: Any = None,
        trim: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/threads/user/posts - Posts"""
        _path = '/v1/threads/user/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if trim is not None: _params['trim'] = trim
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_threads_post(
        self,
        *,
        url: Any = None,
        trim: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/threads/post - Post"""
        _path = '/v1/threads/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if trim is not None: _params['trim'] = trim
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_threads_search(
        self,
        *,
        query: Any = None,
        trim: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/threads/search - Search by Keyword"""
        _path = '/v1/threads/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if trim is not None: _params['trim'] = trim
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_threads_search_users(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/threads/search/users - Search Users"""
        _path = '/v1/threads/search/users'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_bluesky_profile(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/bluesky/profile - Profile"""
        _path = '/v1/bluesky/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_bluesky_user_posts(
        self,
        *,
        handle: Any = None,
        user_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/bluesky/user/posts - Posts"""
        _path = '/v1/bluesky/user/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if user_id is not None: _params['user_id'] = user_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_bluesky_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/bluesky/post - Post"""
        _path = '/v1/bluesky/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_pinterest_search(
        self,
        *,
        query: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/search - Search"""
        _path = '/v1/pinterest/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_pinterest_pin(
        self,
        *,
        url: Any = None,
        trim: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/pin - Pin"""
        _path = '/v1/pinterest/pin'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if trim is not None: _params['trim'] = trim
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_pinterest_user_pins(
        self,
        *,
        handle: Any = None,
        feed: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/user/pins - User Pins"""
        _path = '/v1/pinterest/user/pins'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if feed is not None: _params['feed'] = feed
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_pinterest_user_boards(
        self,
        *,
        handle: Any = None,
        trim: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/user/boards - User Boards"""
        _path = '/v1/pinterest/user/boards'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if trim is not None: _params['trim'] = trim
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_pinterest_profile(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/profile - Profile"""
        _path = '/v1/pinterest/profile'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_pinterest_topic(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/topic - Topic"""
        _path = '/v1/pinterest/topic'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_pinterest_board(
        self,
        *,
        url: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/board - Board"""
        _path = '/v1/pinterest/board'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_google_search(
        self,
        *,
        query: Any = None,
        region: Any = None,
        date_posted: Any = None,
        page: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/google/search - Search"""
        _path = '/v1/google/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if region is not None: _params['region'] = region
        if date_posted is not None: _params['date_posted'] = date_posted
        if page is not None: _params['page'] = page
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_twitch_profile(
        self,
        *,
        handle: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitch/profile - Profile"""
        _path = '/v1/twitch/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_twitch_user_videos(
        self,
        *,
        handle: Any = None,
        filter_by: Any = None,
        sort_by: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitch/user/videos - User Videos"""
        _path = '/v1/twitch/user/videos'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if filter_by is not None: _params['filter_by'] = filter_by
        if sort_by is not None: _params['sort_by'] = sort_by
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_twitch_user_schedule(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitch/user/schedule - User Schedule"""
        _path = '/v1/twitch/user/schedule'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_twitch_clip_transcript(
        self,
        *,
        url: Any = None,
        allow_long_transcription: Any = None,
        use_ai_as_fallback: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitch/clip/transcript - Clip Transcript"""
        _path = '/v1/twitch/clip/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if use_ai_as_fallback is not None: _params['use_ai_as_fallback'] = use_ai_as_fallback
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_twitch_clip(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitch/clip - Clip"""
        _path = '/v1/twitch/clip'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_apple_music_artist(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/apple-music/artist - Artist"""
        _path = '/v1/apple-music/artist'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_apple_music_album(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/apple-music/album - Album"""
        _path = '/v1/apple-music/album'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_apple_music_track(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/apple-music/track - Track"""
        _path = '/v1/apple-music/track'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_apple_music_search(
        self,
        *,
        query: Any = None,
        type: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/apple-music/search - Search"""
        _path = '/v1/apple-music/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if type is not None: _params['type'] = type
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_spotify_profile(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/profile - Profile"""
        _path = '/v1/spotify/profile'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_spotify_artist(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/artist - Artist"""
        _path = '/v1/spotify/artist'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_spotify_track(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/track - Track"""
        _path = '/v1/spotify/track'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_spotify_album(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/album - Album"""
        _path = '/v1/spotify/album'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_spotify_playlist(
        self,
        *,
        id: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/playlist - Playlist"""
        _path = '/v1/spotify/playlist'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_spotify_search(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/search - Search"""
        _path = '/v1/spotify/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_spotify_podcast(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/podcast - Podcast"""
        _path = '/v1/spotify/podcast'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_spotify_podcast_episodes(
        self,
        *,
        id: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/podcast/episodes - Podcast Episodes"""
        _path = '/v1/spotify/podcast/episodes'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_soundcloud_artist(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/soundcloud/artist - Artist"""
        _path = '/v1/soundcloud/artist'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_soundcloud_artist_tracks(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/soundcloud/artist/tracks - Artist Tracks"""
        _path = '/v1/soundcloud/artist/tracks'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_soundcloud_track(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/soundcloud/track - Track"""
        _path = '/v1/soundcloud/track'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_kwai_profile(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kwai/profile - Profile"""
        _path = '/v1/kwai/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_kwai_user_posts(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        count: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kwai/user/posts - User Posts"""
        _path = '/v1/kwai/user/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if count is not None: _params['count'] = count
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_kwai_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kwai/post - Post"""
        _path = '/v1/kwai/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_flickr_search(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/flickr/search - Search"""
        _path = '/v1/flickr/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_flickr_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/flickr/post - Post"""
        _path = '/v1/flickr/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_flickr_profile(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/flickr/profile - Profile"""
        _path = '/v1/flickr/profile'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_flickr_user_posts(
        self,
        *,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/flickr/user/posts - User Posts"""
        _path = '/v1/flickr/user/posts'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_kick_channel_follower_count(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kick/channel/follower-count - Channel Follower Count"""
        _path = '/v1/kick/channel/follower-count'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_kick_livestream(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kick/livestream - Livestream"""
        _path = '/v1/kick/livestream'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_kick_video(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kick/video - Video (VOD)"""
        _path = '/v1/kick/video'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_kick_clip_transcript(
        self,
        *,
        url: Any = None,
        allow_long_transcription: Any = None,
        use_ai_as_fallback: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kick/clip/transcript - Clip Transcript"""
        _path = '/v1/kick/clip/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if use_ai_as_fallback is not None: _params['use_ai_as_fallback'] = use_ai_as_fallback
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_kick_clip(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kick/clip - Clip"""
        _path = '/v1/kick/clip'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_snapchat_profile(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/snapchat/profile - User Profile"""
        _path = '/v1/snapchat/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_snapchat_spotlight(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/snapchat/spotlight - Spotlight by Link"""
        _path = '/v1/snapchat/spotlight'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_snapchat_spotlight_comments(
        self,
        *,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/snapchat/spotlight/comments - Spotlight Comments by Link"""
        _path = '/v1/snapchat/spotlight/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_telegram_channel(
        self,
        *,
        handle: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/telegram/channel - Channel Details"""
        _path = '/v1/telegram/channel'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_telegram_channel_posts(
        self,
        *,
        handle: Any = None,
        cache_max_age: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/telegram/channel/posts - Channel Posts"""
        _path = '/v1/telegram/channel/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_telegram_post(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/telegram/post - Post Details"""
        _path = '/v1/telegram/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_cosmos_profile(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/profile - Profile"""
        _path = '/v1/cosmos/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_cosmos_user_posts(
        self,
        *,
        handle: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/user/posts - User Posts"""
        _path = '/v1/cosmos/user/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_cosmos_user_clusters(
        self,
        *,
        handle: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/user/clusters - User Collections"""
        _path = '/v1/cosmos/user/clusters'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_cosmos_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/post - Post"""
        _path = '/v1/cosmos/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_cosmos_cluster(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/cluster - Collection"""
        _path = '/v1/cosmos/cluster'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_cosmos_cluster_posts(
        self,
        *,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/cluster/posts - Collection Posts"""
        _path = '/v1/cosmos/cluster/posts'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_cosmos_search(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/search - Search"""
        _path = '/v1/cosmos/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_find_social_profiles(
        self,
        *,
        platform: Any = None,
        handle: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/find-social-profiles - Find Social Profiles"""
        _path = '/v1/find-social-profiles'
        _params: dict[str, Any] = {}
        if platform is not None: _params['platform'] = platform
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_find_creator_emails(
        self,
        *,
        platform: Any = None,
        handle: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/find-creator-emails - Find Creator Emails"""
        _path = '/v1/find-creator-emails'
        _params: dict[str, Any] = {}
        if platform is not None: _params['platform'] = platform
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_detect_age_gender(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/detect-age-gender - Get Age and Gender"""
        _path = '/v1/detect-age-gender'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linktree(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linktree - Linktree page"""
        _path = '/v1/linktree'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_komi(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/komi - Komi page"""
        _path = '/v1/komi'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_pillar(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pillar - Pillar page"""
        _path = '/v1/pillar'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linkbio(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkbio - Linkbio page"""
        _path = '/v1/linkbio'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_amazon_shop(
        self,
        *,
        url: Any = None,
        page_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/amazon/shop - Amazon Shop page"""
        _path = '/v1/amazon/shop'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if page_token is not None: _params['pageToken'] = page_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_account_credit_balance(
        self,
        *,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/account/credit-balance - Get credit balance"""
        _path = '/v1/account/credit-balance'
        _params: dict[str, Any] = {}
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_account_get_api_usage(
        self,
        *,
        endpoint: Any = None,
        status_code: Any = None,
        page: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/account/get-api-usage - Get request history"""
        _path = '/v1/account/get-api-usage'
        _params: dict[str, Any] = {}
        if endpoint is not None: _params['endpoint'] = endpoint
        if status_code is not None: _params['statusCode'] = status_code
        if page is not None: _params['page'] = page
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_account_get_daily_usage_count(
        self,
        *,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/account/get-daily-usage-count - Get daily usage"""
        _path = '/v1/account/get-daily-usage-count'
        _params: dict[str, Any] = {}
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_account_get_most_used_routes(
        self,
        *,
        start_time: Any = None,
        end_time: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/account/get-most-used-routes - Get most used routes"""
        _path = '/v1/account/get-most-used-routes'
        _params: dict[str, Any] = {}
        if start_time is not None: _params['start_time'] = start_time
        if end_time is not None: _params['end_time'] = end_time
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    def get_v1_linkme(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkme - Profile"""
        _path = '/v1/linkme'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

class _AsyncGeneratedMixin:
    request: Any
    async def get_v1_tiktok_profile(
        self,
        *,
        handle: Any = None,
        user_id: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/profile - Profile"""
        _path = '/v1/tiktok/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if user_id is not None: _params['user_id'] = user_id
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_profile_region(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/profile/region - Profile Region"""
        _path = '/v1/tiktok/profile/region'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_user_audience(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/user/audience - User's Audience Demographics"""
        _path = '/v1/tiktok/user/audience'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_collection_videos(
        self,
        *,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/collection/videos - Collection Videos"""
        _path = '/v1/tiktok/collection/videos'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v3_tiktok_profile_videos(
        self,
        *,
        handle: Any = None,
        user_id: Any = None,
        sort_by: Any = None,
        region: Any = None,
        include_pinned: Any = None,
        trim: Any = None,
        max_cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v3/tiktok/profile/videos - Profile Videos"""
        _path = '/v3/tiktok/profile/videos'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if user_id is not None: _params['user_id'] = user_id
        if sort_by is not None: _params['sort_by'] = sort_by
        if region is not None: _params['region'] = region
        if include_pinned is not None: _params['include_pinned'] = include_pinned
        if trim is not None: _params['trim'] = trim
        if max_cursor is not None: _params['max_cursor'] = max_cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v2_tiktok_video(
        self,
        *,
        url: Any = None,
        region: Any = None,
        get_transcript: Any = None,
        trim: Any = None,
        download_media: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v2/tiktok/video - Video Info"""
        _path = '/v2/tiktok/video'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if region is not None: _params['region'] = region
        if get_transcript is not None: _params['get_transcript'] = get_transcript
        if trim is not None: _params['trim'] = trim
        if download_media is not None: _params['download_media'] = download_media
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_video_transcript(
        self,
        *,
        url: Any = None,
        language: Any = None,
        allow_long_transcription: Any = None,
        use_ai_as_fallback: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/video/transcript - Transcript"""
        _path = '/v1/tiktok/video/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if language is not None: _params['language'] = language
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if use_ai_as_fallback is not None: _params['use_ai_as_fallback'] = use_ai_as_fallback
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_user_live(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/user/live - Live"""
        _path = '/v1/tiktok/user/live'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_live(
        self,
        *,
        room_id: Any = None,
        user_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/live - Live Info"""
        _path = '/v1/tiktok/live'
        _params: dict[str, Any] = {}
        if room_id is not None: _params['room_id'] = room_id
        if user_id is not None: _params['user_id'] = user_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_video_comments(
        self,
        *,
        url: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/video/comments - Comments"""
        _path = '/v1/tiktok/video/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_video_comment_replies(
        self,
        *,
        comment_id: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/video/comment/replies - Comment Replies"""
        _path = '/v1/tiktok/video/comment/replies'
        _params: dict[str, Any] = {}
        if comment_id is not None: _params['comment_id'] = comment_id
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_user_following(
        self,
        *,
        handle: Any = None,
        trim: Any = None,
        min_time: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/user/following - Following"""
        _path = '/v1/tiktok/user/following'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if trim is not None: _params['trim'] = trim
        if min_time is not None: _params['min_time'] = min_time
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_user_followers(
        self,
        *,
        handle: Any = None,
        user_id: Any = None,
        trim: Any = None,
        min_time: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/user/followers - Followers"""
        _path = '/v1/tiktok/user/followers'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if user_id is not None: _params['user_id'] = user_id
        if trim is not None: _params['trim'] = trim
        if min_time is not None: _params['min_time'] = min_time
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_search_users(
        self,
        *,
        query: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/search/users - Search Users"""
        _path = '/v1/tiktok/search/users'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_search_suggestions(
        self,
        *,
        query: Any = None,
        region: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/search/suggestions - Search Suggestions"""
        _path = '/v1/tiktok/search/suggestions'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if region is not None: _params['region'] = region
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_search_hashtag(
        self,
        *,
        hashtag: Any = None,
        region: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/search/hashtag - Search by Hashtag"""
        _path = '/v1/tiktok/search/hashtag'
        _params: dict[str, Any] = {}
        if hashtag is not None: _params['hashtag'] = hashtag
        if region is not None: _params['region'] = region
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_search_keyword(
        self,
        *,
        query: Any = None,
        date_posted: Any = None,
        sort_by: Any = None,
        region: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/search/keyword - Search by Keyword"""
        _path = '/v1/tiktok/search/keyword'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if date_posted is not None: _params['date_posted'] = date_posted
        if sort_by is not None: _params['sort_by'] = sort_by
        if region is not None: _params['region'] = region
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_search_top(
        self,
        *,
        query: Any = None,
        publish_time: Any = None,
        sort_by: Any = None,
        region: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/search/top - Top Search"""
        _path = '/v1/tiktok/search/top'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if publish_time is not None: _params['publish_time'] = publish_time
        if sort_by is not None: _params['sort_by'] = sort_by
        if region is not None: _params['region'] = region
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_song(
        self,
        *,
        clip_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/song - Get Song Details"""
        _path = '/v1/tiktok/song'
        _params: dict[str, Any] = {}
        if clip_id is not None: _params['clipId'] = clip_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_song_videos(
        self,
        *,
        clip_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/song/videos - TikToks using Song"""
        _path = '/v1/tiktok/song/videos'
        _params: dict[str, Any] = {}
        if clip_id is not None: _params['clipId'] = clip_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_get_trending_feed(
        self,
        *,
        region: Any = None,
        trim: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/get-trending-feed - Trending Feed"""
        _path = '/v1/tiktok/get-trending-feed'
        _params: dict[str, Any] = {}
        if region is not None: _params['region'] = region
        if trim is not None: _params['trim'] = trim
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_shop_search(
        self,
        *,
        query: Any = None,
        region: Any = None,
        page: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/shop/search - Shop Search"""
        _path = '/v1/tiktok/shop/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if region is not None: _params['region'] = region
        if page is not None: _params['page'] = page
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_shop_products(
        self,
        *,
        url: Any = None,
        sort_by: Any = None,
        region: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/shop/products - Shop Products"""
        _path = '/v1/tiktok/shop/products'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if sort_by is not None: _params['sort_by'] = sort_by
        if region is not None: _params['region'] = region
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_product(
        self,
        *,
        url: Any = None,
        region: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/product - Product Details"""
        _path = '/v1/tiktok/product'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if region is not None: _params['region'] = region
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_shop_product_reviews(
        self,
        *,
        url: Any = None,
        product_id: Any = None,
        region: Any = None,
        page: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/shop/product/reviews - Product Reviews"""
        _path = '/v1/tiktok/shop/product/reviews'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if product_id is not None: _params['product_id'] = product_id
        if region is not None: _params['region'] = region
        if page is not None: _params['page'] = page
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_user_showcase(
        self,
        *,
        handle: Any = None,
        region: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/user/showcase - User Showcase"""
        _path = '/v1/tiktok/user/showcase'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if region is not None: _params['region'] = region
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_profile(
        self,
        *,
        handle: Any = None,
        region: Any = None,
        trim: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/profile - Profile"""
        _path = '/v1/instagram/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if region is not None: _params['region'] = region
        if trim is not None: _params['trim'] = trim
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_basic_profile(
        self,
        *,
        user_id: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/basic-profile - Basic Profile"""
        _path = '/v1/instagram/basic-profile'
        _params: dict[str, Any] = {}
        if user_id is not None: _params['userId'] = user_id
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v2_instagram_user_posts(
        self,
        *,
        handle: Any = None,
        region: Any = None,
        require_play_counts: Any = None,
        trim: Any = None,
        next_max_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v2/instagram/user/posts - Posts"""
        _path = '/v2/instagram/user/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if region is not None: _params['region'] = region
        if require_play_counts is not None: _params['require_play_counts'] = require_play_counts
        if trim is not None: _params['trim'] = trim
        if next_max_id is not None: _params['next_max_id'] = next_max_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_user_tagged_posts(
        self,
        *,
        user_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/user/tagged-posts - User Tagged Posts"""
        _path = '/v1/instagram/user/tagged-posts'
        _params: dict[str, Any] = {}
        if user_id is not None: _params['user_id'] = user_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_user_reels(
        self,
        *,
        user_id: Any = None,
        handle: Any = None,
        region: Any = None,
        require_play_counts: Any = None,
        trim: Any = None,
        max_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/user/reels - Reels"""
        _path = '/v1/instagram/user/reels'
        _params: dict[str, Any] = {}
        if user_id is not None: _params['user_id'] = user_id
        if handle is not None: _params['handle'] = handle
        if region is not None: _params['region'] = region
        if require_play_counts is not None: _params['require_play_counts'] = require_play_counts
        if trim is not None: _params['trim'] = trim
        if max_id is not None: _params['max_id'] = max_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_post(
        self,
        *,
        url: Any = None,
        region: Any = None,
        trim: Any = None,
        download_media: Any = None,
        include_play_count: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/post - Post/Reel Info"""
        _path = '/v1/instagram/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if region is not None: _params['region'] = region
        if trim is not None: _params['trim'] = trim
        if download_media is not None: _params['download_media'] = download_media
        if include_play_count is not None: _params['include_play_count'] = include_play_count
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v2_instagram_media_transcript(
        self,
        *,
        url: Any = None,
        allow_long_transcription: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v2/instagram/media/transcript - Transcript"""
        _path = '/v2/instagram/media/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_search(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/search - Search Instagram"""
        _path = '/v1/instagram/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_search_popular(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/search/popular - Popular Search"""
        _path = '/v1/instagram/search/popular'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_search_hashtag(
        self,
        *,
        hashtag: Any = None,
        language: Any = None,
        region: Any = None,
        date_posted: Any = None,
        media_type: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/search/hashtag - Search Hashtag Posts"""
        _path = '/v1/instagram/search/hashtag'
        _params: dict[str, Any] = {}
        if hashtag is not None: _params['hashtag'] = hashtag
        if language is not None: _params['language'] = language
        if region is not None: _params['region'] = region
        if date_posted is not None: _params['date_posted'] = date_posted
        if media_type is not None: _params['media_type'] = media_type
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_search_profiles(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/search/profiles - Search Instagram Profiles"""
        _path = '/v1/instagram/search/profiles'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v2_instagram_reels_search(
        self,
        *,
        query: Any = None,
        language: Any = None,
        region: Any = None,
        date_posted: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        page: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v2/instagram/reels/search - Search Reels"""
        _path = '/v2/instagram/reels/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if language is not None: _params['language'] = language
        if region is not None: _params['region'] = region
        if date_posted is not None: _params['date_posted'] = date_posted
        if start_date is not None: _params['start_date'] = start_date
        if end_date is not None: _params['end_date'] = end_date
        if page is not None: _params['page'] = page
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_audio_reels(
        self,
        *,
        audio_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/audio/reels - Get Reels By Audio Id"""
        _path = '/v1/instagram/audio/reels'
        _params: dict[str, Any] = {}
        if audio_id is not None: _params['audio_id'] = audio_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_reels_trending(
        self,
        *,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/reels/trending - Trending Reels"""
        _path = '/v1/instagram/reels/trending'
        _params: dict[str, Any] = {}
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v2_instagram_post_comments(
        self,
        *,
        url: Any = None,
        include_replies: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v2/instagram/post/comments - Comments"""
        _path = '/v2/instagram/post/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if include_replies is not None: _params['include_replies'] = include_replies
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_post_comment_replies(
        self,
        *,
        url: Any = None,
        comment_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/post/comment/replies - Comment Replies"""
        _path = '/v1/instagram/post/comment/replies'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if comment_id is not None: _params['comment_id'] = comment_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_user_highlights(
        self,
        *,
        user_id: Any = None,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/user/highlights - Story Highlights"""
        _path = '/v1/instagram/user/highlights'
        _params: dict[str, Any] = {}
        if user_id is not None: _params['user_id'] = user_id
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_user_highlight_detail(
        self,
        *,
        id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/user/highlight/detail - Highlights Details"""
        _path = '/v1/instagram/user/highlight/detail'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_profile_post_count(
        self,
        *,
        handle: Any = None,
        allow_estimated: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/profile/post-count - Profile Post Count"""
        _path = '/v1/instagram/profile/post-count'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if allow_estimated is not None: _params['allow_estimated'] = allow_estimated
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_instagram_user_embed(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/instagram/user/embed - Embed HTML"""
        _path = '/v1/instagram/user/embed'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_channel(
        self,
        *,
        channel_id: Any = None,
        handle: Any = None,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel - Channel Details"""
        _path = '/v1/youtube/channel'
        _params: dict[str, Any] = {}
        if channel_id is not None: _params['channelId'] = channel_id
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_channel_videos(
        self,
        *,
        channel_id: Any = None,
        handle: Any = None,
        sort: Any = None,
        include_extras: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel-videos - Channel Videos"""
        _path = '/v1/youtube/channel-videos'
        _params: dict[str, Any] = {}
        if channel_id is not None: _params['channelId'] = channel_id
        if handle is not None: _params['handle'] = handle
        if sort is not None: _params['sort'] = sort
        if include_extras is not None: _params['includeExtras'] = include_extras
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_channel_search(
        self,
        *,
        handle: Any = None,
        query: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel/search - Channel Search"""
        _path = '/v1/youtube/channel/search'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if query is not None: _params['query'] = query
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_channel_playlists(
        self,
        *,
        channel_id: Any = None,
        handle: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel/playlists - Channel Playlists"""
        _path = '/v1/youtube/channel/playlists'
        _params: dict[str, Any] = {}
        if channel_id is not None: _params['channelId'] = channel_id
        if handle is not None: _params['handle'] = handle
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_channel_lives(
        self,
        *,
        channel_id: Any = None,
        handle: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel/lives - Channel Lives"""
        _path = '/v1/youtube/channel/lives'
        _params: dict[str, Any] = {}
        if channel_id is not None: _params['channelId'] = channel_id
        if handle is not None: _params['handle'] = handle
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_channel_community_posts(
        self,
        *,
        channel_id: Any = None,
        handle: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel/community-posts - Channel Community Posts"""
        _path = '/v1/youtube/channel/community-posts'
        _params: dict[str, Any] = {}
        if channel_id is not None: _params['channelId'] = channel_id
        if handle is not None: _params['handle'] = handle
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_channel_shorts(
        self,
        *,
        handle: Any = None,
        channel_id: Any = None,
        sort: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/channel/shorts - Channel Shorts"""
        _path = '/v1/youtube/channel/shorts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if channel_id is not None: _params['channelId'] = channel_id
        if sort is not None: _params['sort'] = sort
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_video(
        self,
        *,
        url: Any = None,
        language: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/video - Video/Short Details"""
        _path = '/v1/youtube/video'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if language is not None: _params['language'] = language
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_video_transcript(
        self,
        *,
        url: Any = None,
        language: Any = None,
        original_audio: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/video/transcript - Transcript"""
        _path = '/v1/youtube/video/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if language is not None: _params['language'] = language
        if original_audio is not None: _params['original_audio'] = original_audio
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_video_sponsors(
        self,
        *,
        url: Any = None,
        language: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/video/sponsors - Video Sponsors"""
        _path = '/v1/youtube/video/sponsors'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if language is not None: _params['language'] = language
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_search(
        self,
        *,
        query: Any = None,
        upload_date: Any = None,
        sort_by: Any = None,
        type: Any = None,
        duration: Any = None,
        region: Any = None,
        include_extras: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/search - Search"""
        _path = '/v1/youtube/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if upload_date is not None: _params['uploadDate'] = upload_date
        if sort_by is not None: _params['sortBy'] = sort_by
        if type is not None: _params['type'] = type
        if duration is not None: _params['duration'] = duration
        if region is not None: _params['region'] = region
        if include_extras is not None: _params['includeExtras'] = include_extras
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_search_typeahead(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/search/typeahead - Search Typeahead"""
        _path = '/v1/youtube/search/typeahead'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_search_hashtag(
        self,
        *,
        hashtag: Any = None,
        type: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/search/hashtag - Search by Hashtag"""
        _path = '/v1/youtube/search/hashtag'
        _params: dict[str, Any] = {}
        if hashtag is not None: _params['hashtag'] = hashtag
        if type is not None: _params['type'] = type
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_video_comments(
        self,
        *,
        url: Any = None,
        order: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/video/comments - Comments"""
        _path = '/v1/youtube/video/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if order is not None: _params['order'] = order
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_video_comment_replies(
        self,
        *,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/video/comment/replies - Comment Replies"""
        _path = '/v1/youtube/video/comment/replies'
        _params: dict[str, Any] = {}
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_shorts_trending(
        self,
        *,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/shorts/trending - Trending Shorts"""
        _path = '/v1/youtube/shorts/trending'
        _params: dict[str, Any] = {}
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_playlist(
        self,
        *,
        playlist_id: Any = None,
        continuation_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/playlist - Playlist"""
        _path = '/v1/youtube/playlist'
        _params: dict[str, Any] = {}
        if playlist_id is not None: _params['playlist_id'] = playlist_id
        if continuation_token is not None: _params['continuationToken'] = continuation_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_youtube_community_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/youtube/community-post - Community Post Details"""
        _path = '/v1/youtube/community-post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_rumble_search(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/rumble/search - Search"""
        _path = '/v1/rumble/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_rumble_channel_videos(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/rumble/channel/videos - Channel Videos"""
        _path = '/v1/rumble/channel/videos'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_rumble_video(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/rumble/video - Video"""
        _path = '/v1/rumble/video'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_rumble_video_transcript(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/rumble/video/transcript - Transcript"""
        _path = '/v1/rumble/video/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_rumble_video_comments(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/rumble/video/comments - Comments"""
        _path = '/v1/rumble/video/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linkedin_profile(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/profile - Person's Profile"""
        _path = '/v1/linkedin/profile'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linkedin_company(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/company - Company Page"""
        _path = '/v1/linkedin/company'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linkedin_company_posts(
        self,
        *,
        url: Any = None,
        page: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/company/posts - Company Posts"""
        _path = '/v1/linkedin/company/posts'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if page is not None: _params['page'] = page
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linkedin_search_jobs(
        self,
        *,
        query: Any = None,
        location: Any = None,
        date_posted: Any = None,
        company_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/search/jobs - Search Jobs"""
        _path = '/v1/linkedin/search/jobs'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if location is not None: _params['location'] = location
        if date_posted is not None: _params['date_posted'] = date_posted
        if company_id is not None: _params['company_id'] = company_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linkedin_search_posts(
        self,
        *,
        query: Any = None,
        date_posted: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/search/posts - Search Posts"""
        _path = '/v1/linkedin/search/posts'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if date_posted is not None: _params['date_posted'] = date_posted
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linkedin_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/post - Post"""
        _path = '/v1/linkedin/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linkedin_job(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/job - Job Details"""
        _path = '/v1/linkedin/job'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linkedin_post_transcript(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/post/transcript - Post Transcript"""
        _path = '/v1/linkedin/post/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_profile(
        self,
        *,
        url: Any = None,
        get_business_hours: Any = None,
        include_gated_profile: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/profile - Profile"""
        _path = '/v1/facebook/profile'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if get_business_hours is not None: _params['get_business_hours'] = get_business_hours
        if include_gated_profile is not None: _params['include_gated_profile'] = include_gated_profile
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_profile_reels(
        self,
        *,
        url: Any = None,
        next_page_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/profile/reels - Profile Reels"""
        _path = '/v1/facebook/profile/reels'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if next_page_id is not None: _params['next_page_id'] = next_page_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_profile_videos(
        self,
        *,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/profile/videos - Profile Videos"""
        _path = '/v1/facebook/profile/videos'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_search_videos(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/search/videos - Search Videos"""
        _path = '/v1/facebook/search/videos'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_profile_photos(
        self,
        *,
        url: Any = None,
        next_page_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/profile/photos - Profile Photos"""
        _path = '/v1/facebook/profile/photos'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if next_page_id is not None: _params['next_page_id'] = next_page_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_profile_posts(
        self,
        *,
        url: Any = None,
        page_id: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/profile/posts - Profile Posts"""
        _path = '/v1/facebook/profile/posts'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if page_id is not None: _params['pageId'] = page_id
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_profile_events(
        self,
        *,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/profile/events - Profile Events"""
        _path = '/v1/facebook/profile/events'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_post(
        self,
        *,
        url: Any = None,
        allow_long_transcription: Any = None,
        get_transcript: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/post - Post"""
        _path = '/v1/facebook/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if get_transcript is not None: _params['get_transcript'] = get_transcript
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_post_transcript(
        self,
        *,
        url: Any = None,
        allow_long_transcription: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/post/transcript - Transcript"""
        _path = '/v1/facebook/post/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_post_comments(
        self,
        *,
        url: Any = None,
        feedback_id: Any = None,
        sort: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/post/comments - Comments"""
        _path = '/v1/facebook/post/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if feedback_id is not None: _params['feedback_id'] = feedback_id
        if sort is not None: _params['sort'] = sort
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_post_comment_replies(
        self,
        *,
        feedback_id: Any = None,
        expansion_token: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/post/comment/replies - Comment Replies"""
        _path = '/v1/facebook/post/comment/replies'
        _params: dict[str, Any] = {}
        if feedback_id is not None: _params['feedback_id'] = feedback_id
        if expansion_token is not None: _params['expansion_token'] = expansion_token
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_group(
        self,
        *,
        url: Any = None,
        group_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/group - Facebook Group Info"""
        _path = '/v1/facebook/group'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if group_id is not None: _params['group_id'] = group_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_group_posts(
        self,
        *,
        url: Any = None,
        group_id: Any = None,
        sort_by: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/group/posts - Facebook Group Posts"""
        _path = '/v1/facebook/group/posts'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if group_id is not None: _params['group_id'] = group_id
        if sort_by is not None: _params['sort_by'] = sort_by
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_answers(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/answers - Facebook Answers"""
        _path = '/v1/facebook/answers'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_github_user(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user - User"""
        _path = '/v1/github/user'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_github_user_repositories(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        type: Any = None,
        sort: Any = None,
        direction: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user/repositories - Repositories"""
        _path = '/v1/github/user/repositories'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if type is not None: _params['type'] = type
        if sort is not None: _params['sort'] = sort
        if direction is not None: _params['direction'] = direction
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_github_user_pull_requests(
        self,
        *,
        handle: Any = None,
        since: Any = None,
        until: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user/pull-requests - Pull Requests"""
        _path = '/v1/github/user/pull-requests'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if since is not None: _params['since'] = since
        if until is not None: _params['until'] = until
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_github_user_activity(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        year: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user/activity - Activity"""
        _path = '/v1/github/user/activity'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if year is not None: _params['year'] = year
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_github_user_followers(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user/followers - Followers"""
        _path = '/v1/github/user/followers'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_github_user_following(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user/following - Following"""
        _path = '/v1/github/user/following'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_github_user_contributions(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        year: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/user/contributions - Contributions"""
        _path = '/v1/github/user/contributions'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if year is not None: _params['year'] = year
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_github_repository(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/repository - Repository"""
        _path = '/v1/github/repository'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_github_trending_repositories(
        self,
        *,
        language: Any = None,
        since: Any = None,
        spoken_language_code: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/trending/repositories - Trending Repositories"""
        _path = '/v1/github/trending/repositories'
        _params: dict[str, Any] = {}
        if language is not None: _params['language'] = language
        if since is not None: _params['since'] = since
        if spoken_language_code is not None: _params['spoken_language_code'] = spoken_language_code
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_github_trending_developers(
        self,
        *,
        language: Any = None,
        since: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/github/trending/developers - Trending Developers"""
        _path = '/v1/github/trending/developers'
        _params: dict[str, Any] = {}
        if language is not None: _params['language'] = language
        if since is not None: _params['since'] = since
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_marketplace_location_search(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/marketplace/location/search - Marketplace Location Search"""
        _path = '/v1/facebook/marketplace/location/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_marketplace_search(
        self,
        *,
        query: Any = None,
        lat: Any = None,
        lng: Any = None,
        category_id: Any = None,
        radius_km: Any = None,
        min_price: Any = None,
        max_price: Any = None,
        sort_by: Any = None,
        delivery_method: Any = None,
        condition: Any = None,
        date_listed: Any = None,
        availability: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/marketplace/search - Marketplace Search"""
        _path = '/v1/facebook/marketplace/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if lat is not None: _params['lat'] = lat
        if lng is not None: _params['lng'] = lng
        if category_id is not None: _params['category_id'] = category_id
        if radius_km is not None: _params['radius_km'] = radius_km
        if min_price is not None: _params['min_price'] = min_price
        if max_price is not None: _params['max_price'] = max_price
        if sort_by is not None: _params['sort_by'] = sort_by
        if delivery_method is not None: _params['delivery_method'] = delivery_method
        if condition is not None: _params['condition'] = condition
        if date_listed is not None: _params['date_listed'] = date_listed
        if availability is not None: _params['availability'] = availability
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_marketplace_item(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/marketplace/item - Marketplace Item"""
        _path = '/v1/facebook/marketplace/item'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_events_search(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/events/search - Search Events"""
        _path = '/v1/facebook/events/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_events(
        self,
        *,
        url: Any = None,
        time: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/events - Events"""
        _path = '/v1/facebook/events'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if time is not None: _params['time'] = time
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_event_details(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/event/details - Event Details"""
        _path = '/v1/facebook/event/details'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_ad_library_ad(
        self,
        *,
        id: Any = None,
        url: Any = None,
        allow_long_transcription: Any = None,
        get_transcript: Any = None,
        trim: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/adLibrary/ad - Ad Details"""
        _path = '/v1/facebook/adLibrary/ad'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if get_transcript is not None: _params['get_transcript'] = get_transcript
        if trim is not None: _params['trim'] = trim
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_ad_library_ad_transcript(
        self,
        *,
        id: Any = None,
        url: Any = None,
        allow_long_transcription: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/adLibrary/ad/transcript - Ad Transcript"""
        _path = '/v1/facebook/adLibrary/ad/transcript'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_ad_library_search_ads(
        self,
        *,
        query: Any = None,
        sort_by: Any = None,
        search_type: Any = None,
        ad_type: Any = None,
        country: Any = None,
        language: Any = None,
        status: Any = None,
        media_type: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/adLibrary/search/ads - Search"""
        _path = '/v1/facebook/adLibrary/search/ads'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if sort_by is not None: _params['sort_by'] = sort_by
        if search_type is not None: _params['search_type'] = search_type
        if ad_type is not None: _params['ad_type'] = ad_type
        if country is not None: _params['country'] = country
        if language is not None: _params['language'] = language
        if status is not None: _params['status'] = status
        if media_type is not None: _params['media_type'] = media_type
        if start_date is not None: _params['start_date'] = start_date
        if end_date is not None: _params['end_date'] = end_date
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def post_v1_facebook_ad_library_search_ads(
        self,
        *,
        query: Any = None,
        sort_by: Any = None,
        search_type: Any = None,
        ad_type: Any = None,
        country: Any = None,
        language: Any = None,
        status: Any = None,
        media_type: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """POST /v1/facebook/adLibrary/search/ads - Search"""
        _path = '/v1/facebook/adLibrary/search/ads'
        _body: dict[str, Any] = {}
        if query is not None: _body['query'] = query
        if sort_by is not None: _body['sort_by'] = sort_by
        if search_type is not None: _body['search_type'] = search_type
        if ad_type is not None: _body['ad_type'] = ad_type
        if country is not None: _body['country'] = country
        if language is not None: _body['language'] = language
        if status is not None: _body['status'] = status
        if media_type is not None: _body['media_type'] = media_type
        if start_date is not None: _body['start_date'] = start_date
        if end_date is not None: _body['end_date'] = end_date
        if trim is not None: _body['trim'] = trim
        if cursor is not None: _body['cursor'] = cursor
        if extra_params: _body.update({k: v for k, v in extra_params.items() if v is not None})
        _params: dict[str, Any] = {}
        return await self.request('POST', _path, params=_params or None, json_body=_body or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_ad_library_company_ads(
        self,
        *,
        page_id: Any = None,
        company_name: Any = None,
        country: Any = None,
        status: Any = None,
        media_type: Any = None,
        language: Any = None,
        sort_by: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/adLibrary/company/ads - Company Ads"""
        _path = '/v1/facebook/adLibrary/company/ads'
        _params: dict[str, Any] = {}
        if page_id is not None: _params['pageId'] = page_id
        if company_name is not None: _params['companyName'] = company_name
        if country is not None: _params['country'] = country
        if status is not None: _params['status'] = status
        if media_type is not None: _params['media_type'] = media_type
        if language is not None: _params['language'] = language
        if sort_by is not None: _params['sort_by'] = sort_by
        if start_date is not None: _params['start_date'] = start_date
        if end_date is not None: _params['end_date'] = end_date
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def post_v1_facebook_ad_library_company_ads(
        self,
        *,
        page_id: Any = None,
        company_name: Any = None,
        country: Any = None,
        status: Any = None,
        media_type: Any = None,
        language: Any = None,
        sort_by: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """POST /v1/facebook/adLibrary/company/ads - Company Ads"""
        _path = '/v1/facebook/adLibrary/company/ads'
        _body: dict[str, Any] = {}
        if page_id is not None: _body['pageId'] = page_id
        if company_name is not None: _body['companyName'] = company_name
        if country is not None: _body['country'] = country
        if status is not None: _body['status'] = status
        if media_type is not None: _body['media_type'] = media_type
        if language is not None: _body['language'] = language
        if sort_by is not None: _body['sort_by'] = sort_by
        if start_date is not None: _body['start_date'] = start_date
        if end_date is not None: _body['end_date'] = end_date
        if trim is not None: _body['trim'] = trim
        if cursor is not None: _body['cursor'] = cursor
        if extra_params: _body.update({k: v for k, v in extra_params.items() if v is not None})
        _params: dict[str, Any] = {}
        return await self.request('POST', _path, params=_params or None, json_body=_body or None, timeout=timeout, headers=headers)

    async def get_v1_facebook_ad_library_search_companies(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/facebook/adLibrary/search/companies - Search for Companies"""
        _path = '/v1/facebook/adLibrary/search/companies'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_ad_library_search(
        self,
        *,
        query: Any = None,
        advertiser_name: Any = None,
        adv_biz_ids: Any = None,
        start_time: Any = None,
        end_time: Any = None,
        region: Any = None,
        sort: Any = None,
        keyword_only: Any = None,
        ad_type: Any = None,
        ad_status: Any = None,
        ages: Any = None,
        ad_reach: Any = None,
        gender: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/ad-library/search - Ad Library Search"""
        _path = '/v1/tiktok/ad-library/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if advertiser_name is not None: _params['advertiser_name'] = advertiser_name
        if adv_biz_ids is not None: _params['adv_biz_ids'] = adv_biz_ids
        if start_time is not None: _params['start_time'] = start_time
        if end_time is not None: _params['end_time'] = end_time
        if region is not None: _params['region'] = region
        if sort is not None: _params['sort'] = sort
        if keyword_only is not None: _params['keyword_only'] = keyword_only
        if ad_type is not None: _params['ad_type'] = ad_type
        if ad_status is not None: _params['ad_status'] = ad_status
        if ages is not None: _params['ages'] = ages
        if ad_reach is not None: _params['ad_reach'] = ad_reach
        if gender is not None: _params['gender'] = gender
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_tiktok_ad_library_ad(
        self,
        *,
        ad_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/tiktok/ad-library/ad - Ad Library Ad"""
        _path = '/v1/tiktok/ad-library/ad'
        _params: dict[str, Any] = {}
        if ad_id is not None: _params['ad_id'] = ad_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_google_company_ads(
        self,
        *,
        domain: Any = None,
        advertiser_id: Any = None,
        topic: Any = None,
        region: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        platform: Any = None,
        format: Any = None,
        get_ad_details: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/google/company/ads - Company Ads"""
        _path = '/v1/google/company/ads'
        _params: dict[str, Any] = {}
        if domain is not None: _params['domain'] = domain
        if advertiser_id is not None: _params['advertiser_id'] = advertiser_id
        if topic is not None: _params['topic'] = topic
        if region is not None: _params['region'] = region
        if start_date is not None: _params['start_date'] = start_date
        if end_date is not None: _params['end_date'] = end_date
        if platform is not None: _params['platform'] = platform
        if format is not None: _params['format'] = format
        if get_ad_details is not None: _params['get_ad_details'] = get_ad_details
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_google_ad(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/google/ad - Ad Details"""
        _path = '/v1/google/ad'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_google_ad_library_advertisers_search(
        self,
        *,
        query: Any = None,
        region: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/google/adLibrary/advertisers/search - Advertiser Search"""
        _path = '/v1/google/adLibrary/advertisers/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if region is not None: _params['region'] = region
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linkedin_ads_search(
        self,
        *,
        company: Any = None,
        keyword: Any = None,
        company_id: Any = None,
        countries: Any = None,
        start_date: Any = None,
        end_date: Any = None,
        pagination_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/ads/search - Search Ads"""
        _path = '/v1/linkedin/ads/search'
        _params: dict[str, Any] = {}
        if company is not None: _params['company'] = company
        if keyword is not None: _params['keyword'] = keyword
        if company_id is not None: _params['companyId'] = company_id
        if countries is not None: _params['countries'] = countries
        if start_date is not None: _params['startDate'] = start_date
        if end_date is not None: _params['endDate'] = end_date
        if pagination_token is not None: _params['paginationToken'] = pagination_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linkedin_ad(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkedin/ad - Ad Details"""
        _path = '/v1/linkedin/ad'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_twitter_search_posts(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/search/posts - Search Posts"""
        _path = '/v1/twitter/search/posts'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_twitter_profile(
        self,
        *,
        handle: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/profile - Profile"""
        _path = '/v1/twitter/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_twitter_user_tweets(
        self,
        *,
        handle: Any = None,
        trim: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/user-tweets - User Tweets"""
        _path = '/v1/twitter/user-tweets'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if trim is not None: _params['trim'] = trim
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_twitter_tweet(
        self,
        *,
        url: Any = None,
        trim: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/tweet - Tweet Details"""
        _path = '/v1/twitter/tweet'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if trim is not None: _params['trim'] = trim
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_twitter_tweet_transcript(
        self,
        *,
        url: Any = None,
        allow_long_transcription: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/tweet/transcript - Transcript"""
        _path = '/v1/twitter/tweet/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_twitter_community(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/community - Community"""
        _path = '/v1/twitter/community'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_twitter_community_tweets(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitter/community/tweets - Community Tweets"""
        _path = '/v1/twitter/community/tweets'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_reddit_profile(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/profile - Profile"""
        _path = '/v1/reddit/profile'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_reddit_subreddit_details(
        self,
        *,
        subreddit: Any = None,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/subreddit/details - Subreddit Details"""
        _path = '/v1/reddit/subreddit/details'
        _params: dict[str, Any] = {}
        if subreddit is not None: _params['subreddit'] = subreddit
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_reddit_subreddit(
        self,
        *,
        subreddit: Any = None,
        timeframe: Any = None,
        sort: Any = None,
        trim: Any = None,
        cache_max_age: Any = None,
        after: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/subreddit - Subreddit Posts"""
        _path = '/v1/reddit/subreddit'
        _params: dict[str, Any] = {}
        if subreddit is not None: _params['subreddit'] = subreddit
        if timeframe is not None: _params['timeframe'] = timeframe
        if sort is not None: _params['sort'] = sort
        if trim is not None: _params['trim'] = trim
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if after is not None: _params['after'] = after
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_reddit_subreddit_search(
        self,
        *,
        subreddit: Any = None,
        query: Any = None,
        sort: Any = None,
        timeframe: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/subreddit/search - Subreddit Search"""
        _path = '/v1/reddit/subreddit/search'
        _params: dict[str, Any] = {}
        if subreddit is not None: _params['subreddit'] = subreddit
        if query is not None: _params['query'] = query
        if sort is not None: _params['sort'] = sort
        if timeframe is not None: _params['timeframe'] = timeframe
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_reddit_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/post - Post"""
        _path = '/v1/reddit/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_reddit_post_comments(
        self,
        *,
        url: Any = None,
        sort: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/post/comments - Post Comments"""
        _path = '/v1/reddit/post/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if sort is not None: _params['sort'] = sort
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def post_v1_reddit_post_comments(
        self,
        *,
        url: Any = None,
        sort: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """POST /v1/reddit/post/comments - Post Comments"""
        _path = '/v1/reddit/post/comments'
        _body: dict[str, Any] = {}
        if url is not None: _body['url'] = url
        if sort is not None: _body['sort'] = sort
        if trim is not None: _body['trim'] = trim
        if cursor is not None: _body['cursor'] = cursor
        if extra_params: _body.update({k: v for k, v in extra_params.items() if v is not None})
        _params: dict[str, Any] = {}
        return await self.request('POST', _path, params=_params or None, json_body=_body or None, timeout=timeout, headers=headers)

    async def get_v1_reddit_post_transcript(
        self,
        *,
        url: Any = None,
        language: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/post/transcript - Post Transcript"""
        _path = '/v1/reddit/post/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if language is not None: _params['language'] = language
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_reddit_search(
        self,
        *,
        query: Any = None,
        filter: Any = None,
        sort: Any = None,
        timeframe: Any = None,
        trim: Any = None,
        after: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/reddit/search - Search"""
        _path = '/v1/reddit/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if filter is not None: _params['filter'] = filter
        if sort is not None: _params['sort'] = sort
        if timeframe is not None: _params['timeframe'] = timeframe
        if trim is not None: _params['trim'] = trim
        if after is not None: _params['after'] = after
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_truthsocial_profile(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/truthsocial/profile - Profile"""
        _path = '/v1/truthsocial/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_truthsocial_user_posts(
        self,
        *,
        handle: Any = None,
        user_id: Any = None,
        trim: Any = None,
        next_max_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/truthsocial/user/posts - User Posts"""
        _path = '/v1/truthsocial/user/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if user_id is not None: _params['user_id'] = user_id
        if trim is not None: _params['trim'] = trim
        if next_max_id is not None: _params['next_max_id'] = next_max_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_truthsocial_post(
        self,
        *,
        url: Any = None,
        download_media: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/truthsocial/post - Post"""
        _path = '/v1/truthsocial/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if download_media is not None: _params['download_media'] = download_media
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_threads_profile(
        self,
        *,
        handle: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/threads/profile - Profile"""
        _path = '/v1/threads/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_threads_user_posts(
        self,
        *,
        handle: Any = None,
        trim: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/threads/user/posts - Posts"""
        _path = '/v1/threads/user/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if trim is not None: _params['trim'] = trim
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_threads_post(
        self,
        *,
        url: Any = None,
        trim: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/threads/post - Post"""
        _path = '/v1/threads/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if trim is not None: _params['trim'] = trim
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_threads_search(
        self,
        *,
        query: Any = None,
        trim: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/threads/search - Search by Keyword"""
        _path = '/v1/threads/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if trim is not None: _params['trim'] = trim
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_threads_search_users(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/threads/search/users - Search Users"""
        _path = '/v1/threads/search/users'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_bluesky_profile(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/bluesky/profile - Profile"""
        _path = '/v1/bluesky/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_bluesky_user_posts(
        self,
        *,
        handle: Any = None,
        user_id: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/bluesky/user/posts - Posts"""
        _path = '/v1/bluesky/user/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if user_id is not None: _params['user_id'] = user_id
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_bluesky_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/bluesky/post - Post"""
        _path = '/v1/bluesky/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_pinterest_search(
        self,
        *,
        query: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/search - Search"""
        _path = '/v1/pinterest/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_pinterest_pin(
        self,
        *,
        url: Any = None,
        trim: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/pin - Pin"""
        _path = '/v1/pinterest/pin'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if trim is not None: _params['trim'] = trim
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_pinterest_user_pins(
        self,
        *,
        handle: Any = None,
        feed: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/user/pins - User Pins"""
        _path = '/v1/pinterest/user/pins'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if feed is not None: _params['feed'] = feed
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_pinterest_user_boards(
        self,
        *,
        handle: Any = None,
        trim: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/user/boards - User Boards"""
        _path = '/v1/pinterest/user/boards'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if trim is not None: _params['trim'] = trim
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_pinterest_profile(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/profile - Profile"""
        _path = '/v1/pinterest/profile'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_pinterest_topic(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/topic - Topic"""
        _path = '/v1/pinterest/topic'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_pinterest_board(
        self,
        *,
        url: Any = None,
        trim: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pinterest/board - Board"""
        _path = '/v1/pinterest/board'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if trim is not None: _params['trim'] = trim
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_google_search(
        self,
        *,
        query: Any = None,
        region: Any = None,
        date_posted: Any = None,
        page: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/google/search - Search"""
        _path = '/v1/google/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if region is not None: _params['region'] = region
        if date_posted is not None: _params['date_posted'] = date_posted
        if page is not None: _params['page'] = page
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_twitch_profile(
        self,
        *,
        handle: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitch/profile - Profile"""
        _path = '/v1/twitch/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_twitch_user_videos(
        self,
        *,
        handle: Any = None,
        filter_by: Any = None,
        sort_by: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitch/user/videos - User Videos"""
        _path = '/v1/twitch/user/videos'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if filter_by is not None: _params['filter_by'] = filter_by
        if sort_by is not None: _params['sort_by'] = sort_by
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_twitch_user_schedule(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitch/user/schedule - User Schedule"""
        _path = '/v1/twitch/user/schedule'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_twitch_clip_transcript(
        self,
        *,
        url: Any = None,
        allow_long_transcription: Any = None,
        use_ai_as_fallback: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitch/clip/transcript - Clip Transcript"""
        _path = '/v1/twitch/clip/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if use_ai_as_fallback is not None: _params['use_ai_as_fallback'] = use_ai_as_fallback
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_twitch_clip(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/twitch/clip - Clip"""
        _path = '/v1/twitch/clip'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_apple_music_artist(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/apple-music/artist - Artist"""
        _path = '/v1/apple-music/artist'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_apple_music_album(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/apple-music/album - Album"""
        _path = '/v1/apple-music/album'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_apple_music_track(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/apple-music/track - Track"""
        _path = '/v1/apple-music/track'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_apple_music_search(
        self,
        *,
        query: Any = None,
        type: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/apple-music/search - Search"""
        _path = '/v1/apple-music/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if type is not None: _params['type'] = type
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_spotify_profile(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/profile - Profile"""
        _path = '/v1/spotify/profile'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_spotify_artist(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/artist - Artist"""
        _path = '/v1/spotify/artist'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_spotify_track(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/track - Track"""
        _path = '/v1/spotify/track'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_spotify_album(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/album - Album"""
        _path = '/v1/spotify/album'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_spotify_playlist(
        self,
        *,
        id: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/playlist - Playlist"""
        _path = '/v1/spotify/playlist'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_spotify_search(
        self,
        *,
        query: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/search - Search"""
        _path = '/v1/spotify/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_spotify_podcast(
        self,
        *,
        id: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/podcast - Podcast"""
        _path = '/v1/spotify/podcast'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_spotify_podcast_episodes(
        self,
        *,
        id: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/spotify/podcast/episodes - Podcast Episodes"""
        _path = '/v1/spotify/podcast/episodes'
        _params: dict[str, Any] = {}
        if id is not None: _params['id'] = id
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_soundcloud_artist(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/soundcloud/artist - Artist"""
        _path = '/v1/soundcloud/artist'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_soundcloud_artist_tracks(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/soundcloud/artist/tracks - Artist Tracks"""
        _path = '/v1/soundcloud/artist/tracks'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_soundcloud_track(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/soundcloud/track - Track"""
        _path = '/v1/soundcloud/track'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_kwai_profile(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kwai/profile - Profile"""
        _path = '/v1/kwai/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_kwai_user_posts(
        self,
        *,
        handle: Any = None,
        url: Any = None,
        count: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kwai/user/posts - User Posts"""
        _path = '/v1/kwai/user/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if url is not None: _params['url'] = url
        if count is not None: _params['count'] = count
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_kwai_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kwai/post - Post"""
        _path = '/v1/kwai/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_flickr_search(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/flickr/search - Search"""
        _path = '/v1/flickr/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_flickr_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/flickr/post - Post"""
        _path = '/v1/flickr/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_flickr_profile(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/flickr/profile - Profile"""
        _path = '/v1/flickr/profile'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_flickr_user_posts(
        self,
        *,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/flickr/user/posts - User Posts"""
        _path = '/v1/flickr/user/posts'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_kick_channel_follower_count(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kick/channel/follower-count - Channel Follower Count"""
        _path = '/v1/kick/channel/follower-count'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_kick_livestream(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kick/livestream - Livestream"""
        _path = '/v1/kick/livestream'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_kick_video(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kick/video - Video (VOD)"""
        _path = '/v1/kick/video'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_kick_clip_transcript(
        self,
        *,
        url: Any = None,
        allow_long_transcription: Any = None,
        use_ai_as_fallback: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kick/clip/transcript - Clip Transcript"""
        _path = '/v1/kick/clip/transcript'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if allow_long_transcription is not None: _params['allow_long_transcription'] = allow_long_transcription
        if use_ai_as_fallback is not None: _params['use_ai_as_fallback'] = use_ai_as_fallback
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_kick_clip(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/kick/clip - Clip"""
        _path = '/v1/kick/clip'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_snapchat_profile(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/snapchat/profile - User Profile"""
        _path = '/v1/snapchat/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_snapchat_spotlight(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/snapchat/spotlight - Spotlight by Link"""
        _path = '/v1/snapchat/spotlight'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_snapchat_spotlight_comments(
        self,
        *,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/snapchat/spotlight/comments - Spotlight Comments by Link"""
        _path = '/v1/snapchat/spotlight/comments'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_telegram_channel(
        self,
        *,
        handle: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/telegram/channel - Channel Details"""
        _path = '/v1/telegram/channel'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_telegram_channel_posts(
        self,
        *,
        handle: Any = None,
        cache_max_age: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/telegram/channel/posts - Channel Posts"""
        _path = '/v1/telegram/channel/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_telegram_post(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/telegram/post - Post Details"""
        _path = '/v1/telegram/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_cosmos_profile(
        self,
        *,
        handle: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/profile - Profile"""
        _path = '/v1/cosmos/profile'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_cosmos_user_posts(
        self,
        *,
        handle: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/user/posts - User Posts"""
        _path = '/v1/cosmos/user/posts'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_cosmos_user_clusters(
        self,
        *,
        handle: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/user/clusters - User Collections"""
        _path = '/v1/cosmos/user/clusters'
        _params: dict[str, Any] = {}
        if handle is not None: _params['handle'] = handle
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_cosmos_post(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/post - Post"""
        _path = '/v1/cosmos/post'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_cosmos_cluster(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/cluster - Collection"""
        _path = '/v1/cosmos/cluster'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_cosmos_cluster_posts(
        self,
        *,
        url: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/cluster/posts - Collection Posts"""
        _path = '/v1/cosmos/cluster/posts'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_cosmos_search(
        self,
        *,
        query: Any = None,
        cursor: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/cosmos/search - Search"""
        _path = '/v1/cosmos/search'
        _params: dict[str, Any] = {}
        if query is not None: _params['query'] = query
        if cursor is not None: _params['cursor'] = cursor
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_find_social_profiles(
        self,
        *,
        platform: Any = None,
        handle: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/find-social-profiles - Find Social Profiles"""
        _path = '/v1/find-social-profiles'
        _params: dict[str, Any] = {}
        if platform is not None: _params['platform'] = platform
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_find_creator_emails(
        self,
        *,
        platform: Any = None,
        handle: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/find-creator-emails - Find Creator Emails"""
        _path = '/v1/find-creator-emails'
        _params: dict[str, Any] = {}
        if platform is not None: _params['platform'] = platform
        if handle is not None: _params['handle'] = handle
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_detect_age_gender(
        self,
        *,
        url: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/detect-age-gender - Get Age and Gender"""
        _path = '/v1/detect-age-gender'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linktree(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linktree - Linktree page"""
        _path = '/v1/linktree'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_komi(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/komi - Komi page"""
        _path = '/v1/komi'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_pillar(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/pillar - Pillar page"""
        _path = '/v1/pillar'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linkbio(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkbio - Linkbio page"""
        _path = '/v1/linkbio'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_amazon_shop(
        self,
        *,
        url: Any = None,
        page_token: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/amazon/shop - Amazon Shop page"""
        _path = '/v1/amazon/shop'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if page_token is not None: _params['pageToken'] = page_token
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_account_credit_balance(
        self,
        *,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/account/credit-balance - Get credit balance"""
        _path = '/v1/account/credit-balance'
        _params: dict[str, Any] = {}
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_account_get_api_usage(
        self,
        *,
        endpoint: Any = None,
        status_code: Any = None,
        page: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/account/get-api-usage - Get request history"""
        _path = '/v1/account/get-api-usage'
        _params: dict[str, Any] = {}
        if endpoint is not None: _params['endpoint'] = endpoint
        if status_code is not None: _params['statusCode'] = status_code
        if page is not None: _params['page'] = page
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_account_get_daily_usage_count(
        self,
        *,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/account/get-daily-usage-count - Get daily usage"""
        _path = '/v1/account/get-daily-usage-count'
        _params: dict[str, Any] = {}
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_account_get_most_used_routes(
        self,
        *,
        start_time: Any = None,
        end_time: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/account/get-most-used-routes - Get most used routes"""
        _path = '/v1/account/get-most-used-routes'
        _params: dict[str, Any] = {}
        if start_time is not None: _params['start_time'] = start_time
        if end_time is not None: _params['end_time'] = end_time
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)

    async def get_v1_linkme(
        self,
        *,
        url: Any = None,
        cache_max_age: Any = None,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = None,
        **extra_params: Any,
    ) -> Any:
        """GET /v1/linkme - Profile"""
        _path = '/v1/linkme'
        _params: dict[str, Any] = {}
        if url is not None: _params['url'] = url
        if cache_max_age is not None: _params['cache_max_age'] = cache_max_age
        if extra_params: _params.update({k: v for k, v in extra_params.items() if v is not None})
        return await self.request('GET', _path, params=_params or None, timeout=timeout, headers=headers)
