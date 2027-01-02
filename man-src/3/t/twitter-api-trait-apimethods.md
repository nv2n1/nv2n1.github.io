---
title: "Twitter::API::Trait::ApiMethods(3)"
name: "twitter-api-trait-apimethods"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api-trait-apimethods/"
description: "Twitter::API::Trait::ApiMethods – Convenient API Methods"
---

<p>Twitter::API::Trait::ApiMethods – Convenient API Methods</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>DESCRIPTION</h2>
<p>This trait provides convenient methods for calling API endpoints. They are Net::Twitter compatible, with the same names and calling conventions.</p>
<p>Refer to Twitter's API documentation &lt;https://developer.twitter.com/en/docs/api-reference-index&gt; for details about each method's parameters.</p>
<p>These methods are simply shorthand forms of &quot;get&quot; and &quot;post&quot;. All methods can be called with a parameters hashref. It can be omitted for endpoints that do not require any parameters, such as &quot;mentions&quot;. For example, all of these calls are equivalent:</p>

<pre>    $client-&gt;mentions;
    $client-&gt;mentions({});
    $client-&gt;get('statuses/mentions_timeline');
    $client-&gt;get('statuses/mentions_timeline', {});
</pre>
<p>Use the parameters hashref to pass optional parameters. For example,</p>

<pre>    $client-&gt;mentions({ count =&gt; 200, trim_user=&gt;'true' });
</pre>
<p>Some methods, with required parameters, can take positional parameters. For example, &quot;geo_id&quot; requires a &quot;place_id&quot; parameter. These calls are equivalent:</p>

<pre>    $client-&gt;place_id($place);
    $client-&gt;place_id({ place_id =&gt; $place });
</pre>
<p>When positional parameters are allowed, they must be specified in the correct order, but they don't all need to be specified. Those not specified positionally can be added to the parameters hashref. For example, these calls are equivalent:</p>

<pre>    $client-&gt;add_collection_entry($id, $tweet_id);
    $client-&gt;add_collection_entry($id, { tweet_id =&gt; $tweet_id);
    $client-&gt;add_collection_entry({ id =&gt; $id, tweet_id =&gt; $tweet_id });
</pre>
<p>Many calls require a &quot;screen_name&quot; or &quot;user_id&quot;. Where noted, you may pass either ID as the first positional parameter. Twitter::API will inspect the value. If it contains only digits, it will be considered a &quot;user_id&quot;. Otherwise, it will be considered a &quot;screen_name&quot;. Best practice is to explicitly declare the ID type by passing it in the parameters hashref, because it is possible to for users to set their screen names to a string of digits, making the inferred ID ambiguous. These calls are equivalent:</p>

<pre>   $client-&gt;create_block('realDonaldTrump');
   $client-&gt;create_block({ screen_name =&gt; 'realDonaldTrump' });
</pre>
<p>Since all of these methods simple resolve to a &quot;get&quot; or &quot;post&quot; call, see the Twitter::API for details about return values and error handling.</p> <h2>METHODS</h2> <h3>account_settings([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/get-account-settings&gt;</p> <h3>blocking([ \%args ])</h3>
<p>Aliases: blocks_list</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/mute-block-report-users/api-reference/get-blocks-list&gt;</p> <h3>blocking_ids([ \%args ])</h3>
<p>Aliases: blocks_ids</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/mute-block-report-users/api-reference/get-blocks-ids&gt;</p> <h3>collection_entries([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/curate-a-collection/api-reference/get-collections-entries&gt;</p> <h3>collections([ $screen_name | $user_id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/curate-a-collection/api-reference/get-collections-list&gt;</p> <h3>favorites([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/get-favorites-list&gt;</p> <h3>followers([ \%args ])</h3>
<p>Aliases: followers_list</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-followers-list&gt;</p> <h3>followers_ids([ $screen_name | $user_id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-followers-ids&gt;</p> <h3>friends([ \%args ])</h3>
<p>Aliases: friends_list</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-friends-list&gt;</p> <h3>friends_ids([ \%args ])</h3>
<p>Aliases: following_ids</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-friends-ids&gt;</p> <h3>friendships_incoming([ \%args ])</h3>
<p>Aliases: incoming_friendships</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-friendships-incoming&gt;</p> <h3>friendships_outgoing([ \%args ])</h3>
<p>Aliases: outgoing_friendships</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-friendships-outgoing&gt;</p> <h3>geo_id([ $place_id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/geo/place-information/api-reference/get-geo-id-place_id&gt;</p> <h3>geo_search([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/geo/places-near-location/api-reference/get-geo-search&gt;</p> <h3>get_configuration([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/developer-utilities/configuration/api-reference/get-help-configuration&gt;</p> <h3>get_languages([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/developer-utilities/supported-languages/api-reference/get-help-languages&gt;</p> <h3>get_list([ \%args ])</h3>
<p>Aliases: show_list</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/get-lists-show&gt;</p> <h3>get_lists([ \%args ])</h3>
<p>Aliases: list_lists, all_subscriptions</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/get-lists-list&gt;</p> <h3>get_privacy_policy([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/developer-utilities/privacy-policy/api-reference/get-help-privacy&gt;</p> <h3>get_tos([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/developer-utilities/terms-of-service/api-reference/get-help-tos&gt;</p> <h3>home_timeline([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/timelines/api-reference/get-statuses-home_timeline&gt;</p> <h3>list_members([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/get-lists-members&gt;</p> <h3>list_memberships([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/get-lists-memberships&gt;</p> <h3>list_ownerships([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/get-lists-ownerships&gt;</p> <h3>list_statuses([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/get-lists-statuses&gt;</p> <h3>list_subscribers([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/get-lists-subscribers&gt;</p> <h3>list_subscriptions([ \%args ])</h3>
<p>Aliases: subscriptions</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/get-lists-subscriptions&gt;</p> <h3>lookup_friendships([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-friendships-lookup&gt;</p> <h3>lookup_statuses([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/get-statuses-lookup&gt;</p> <h3>lookup_users([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-users-lookup&gt;</p> <h3>mentions([ \%args ])</h3>
<p>Aliases: replies, mentions_timeline</p>
<p>&lt;https://developer.twitter.com/en/docs/tweets/timelines/api-reference/get-statuses-mentions_timeline&gt;</p> <h3>mutes([ \%args ])</h3>
<p>Aliases: muting_ids, muted_ids</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/mute-block-report-users/api-reference/get-mutes-users-ids&gt;</p> <h3>muting([ \%args ])</h3>
<p>Aliases: mutes_list</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/mute-block-report-users/api-reference/get-mutes-users-list&gt;</p> <h3>no_retweet_ids([ \%args ])</h3>
<p>Aliases: no_retweets_ids</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-friendships-no_retweets-ids&gt;</p> <h3>oembed([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/get-statuses-oembed&gt;</p> <h3>profile_banner([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/get-users-profile_banner&gt;</p> <h3>rate_limit_status([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/developer-utilities/rate-limit-status/api-reference/get-application-rate_limit_status&gt;</p> <h3>retweeters_ids([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/get-statuses-retweeters-ids&gt;</p> <h3>retweets([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/get-statuses-retweets-id&gt;</p> <h3>retweets_of_me([ \%args ])</h3>
<p>Aliases: retweeted_of_me</p>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/get-statuses-retweets_of_me&gt;</p> <h3>reverse_geocode([ $lat, [ $long, ]][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/geo/places-near-location/api-reference/get-geo-reverse_geocode&gt;</p> <h3>saved_searches([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/get-saved_searches-list&gt;</p> <h3>search([ $q, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/search/api-reference/get-search-tweets&gt;</p> <h3>sent_direct_messages([ \%args ])</h3>
<p>Aliases: direct_messages_sent</p>
<p>&lt;https://developer.twitter.com/en/docs/direct-messages/sending-and-receiving/api-reference/get-sent-message&gt;</p> <h3>show_friendship([ \%args ])</h3>
<p>Aliases: show_relationship</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-friendships-show&gt;</p> <h3>show_list_member([ \%args ])</h3>
<p>Aliases: is_list_member</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/get-lists-members-show&gt;</p> <h3>show_list_subscriber([ \%args ])</h3>
<p>Aliases: is_list_subscriber, is_subscriber_lists</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/get-lists-subscribers-show&gt;</p> <h3>show_saved_search([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/get-saved_searches-show-id&gt;</p> <h3>show_status([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/get-statuses-show-id&gt;</p> <h3>show_user([ $screen_name | $user_id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-users-show&gt;</p> <h3>suggestion_categories([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-users-suggestions&gt;</p> <h3>trends_available([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/trends/locations-with-trending-topics/api-reference/get-trends-available&gt;</p> <h3>trends_closest([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/trends/locations-with-trending-topics/api-reference/get-trends-closest&gt;</p> <h3>trends_place([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/trends/trends-for-location/api-reference/get-trends-place&gt;</p> <h3>user_suggestions([ $slug, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-users-suggestions-slug-members&gt;</p> <h3>user_suggestions_for([ $slug, ][ \%args ])</h3>
<p>Aliases: follow_suggestions</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-users-suggestions-slug&gt;</p> <h3>user_timeline([ $screen_name | $user_id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/timelines/api-reference/get-statuses-user_timeline&gt;</p> <h3>users_search([ $q, ][ \%args ])</h3>
<p>Aliases: find_people, search_users</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/get-users-search&gt;</p> <h3>verify_credentials([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/get-account-verify_credentials&gt;</p> <h3>add_collection_entry([ $id, [ $tweet_id, ]][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/curate-a-collection/api-reference/post-collections-entries-add&gt;</p> <h3>add_list_member([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/post-lists-members-create&gt;</p> <h3>create_block([ $screen_name | $user_id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/mute-block-report-users/api-reference/post-blocks-create&gt;</p> <h3>create_collection([ $name, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/curate-a-collection/api-reference/post-collections-create&gt;</p> <h3>create_favorite([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/post-favorites-create&gt;</p> <h3>create_friend([ $screen_name | $user_id, ][ \%args ])</h3>
<p>Aliases: follow, follow_new, create_friendship</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/post-friendships-create&gt;</p> <h3>create_list([ $name, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/post-lists-create&gt;</p> <h3>create_media_metadata([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/media/upload-media/api-reference/post-media-metadata-create&gt;</p> <h3>create_mute([ $screen_name | $user_id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/mute-block-report-users/api-reference/post-mutes-users-create&gt;</p>
<p>Alias: mute</p> <h3>create_saved_search([ $query, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/post-saved_searches-create&gt;</p> <h3>curate_collection([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/curate-a-collection/api-reference/post-collections-entries-curate&gt;</p> <h3>delete_list([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/post-lists-destroy&gt;</p> <h3>delete_list_member([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/post-lists-members-destroy&gt;</p> <h3>destroy_block([ $screen_name | $user_id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/mute-block-report-users/api-reference/post-blocks-destroy&gt;</p> <h3>destroy_collection([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/curate-a-collection/api-reference/post-collections-destroy&gt;</p> <h3>destroy_favorite([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/post-favorites-destroy&gt;</p> <h3>destroy_friend([ $screen_name | $user_id, ][ \%args ])</h3>
<p>Aliases: unfollow, destroy_friendship</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/post-friendships-destroy&gt;</p> <h3>destroy_mute([ $screen_name | $user_id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/mute-block-report-users/api-reference/post-mutes-users-destroy&gt;</p>
<p>Alias: unmute</p> <h3>destroy_saved_search([ $id, ][ \%args ])</h3>
<p>Aliases: delete_saved_search</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/post-saved_searches-destroy-id&gt;</p> <h3>destroy_status([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/post-statuses-destroy-id&gt;</p> <h3>members_create_all([ \%args ])</h3>
<p>Aliases: add_list_members</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/post-lists-members-create_all&gt;</p> <h3>members_destroy_all([ \%args ])</h3>
<p>Aliases: remove_list_members</p>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/post-lists-members-destroy_all&gt;</p> <h3>move_collection_entry([ $id, [ $tweet_id, [ $relative_to, ]]][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/curate-a-collection/api-reference/post-collections-entries-move&gt;</p> <h3>remove_collection_entry([ $id, [ $tweet_id, ]][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/curate-a-collection/api-reference/post-collections-entries-remove&gt;</p> <h3>remove_profile_banner([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/post-account-remove_profile_banner&gt;</p> <h3>report_spam([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/mute-block-report-users/api-reference/post-users-report_spam&gt;</p> <h3>retweet([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/post-statuses-retweet-id&gt;</p> <h3>subscribe_list([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/post-lists-subscribers-create&gt;</p> <h3>unretweet([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/post-statuses-unretweet-id&gt;</p> <h3>unsubscribe_list([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/post-lists-subscribers-destroy&gt;</p> <h3>update([ $status, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/post-and-engage/api-reference/post-statuses-update&gt;</p> <h3>update_account_settings([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/post-account-settings&gt;</p> <h3>update_collection([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/tweets/curate-a-collection/api-reference/post-collections-update&gt;</p> <h3>update_friendship([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/follow-search-get-users/api-reference/post-friendships-update&gt;</p> <h3>update_list([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/create-manage-lists/api-reference/post-lists-update&gt;</p> <h3>update_profile([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/post-account-update_profile&gt;</p> <h3>update_profile_background_image([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/post-account-update_profile_background_image&gt;</p> <h3>update_profile_banner([ $banner, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/post-account-update_profile_banner&gt;</p> <h3>update_profile_image([ $image, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/accounts-and-users/manage-account-settings/api-reference/post-account-update_profile_image&gt;</p> <h3>upload_media([ $media, ][ \%args ])</h3>
<p>Aliases: upload</p>
<p>&lt;https://developer.twitter.com/en/docs/media/upload-media/api-reference/post-media-upload&gt;</p> <h3>direct_messages_events([ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/direct-messages/sending-and-receiving/api-reference/list-events.html&gt;</p> <h3>show_direct_messages_event([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/direct-messages/sending-and-receiving/api-reference/get-event&gt;</p> <h3>destroy_direct_messages_event([ $id, ][ \%args ])</h3>
<p>&lt;https://developer.twitter.com/en/docs/direct-messages/sending-and-receiving/api-reference/delete-message-event&gt;</p> <h3>new_direct_messages_event([$text, $recipient_id ] | [ \%event ], [ \%args ])</h3>
<p>For simple usage, pass text and recipient ID:</p>

<pre>    $client-&gt;new_dirrect_messages_event($text, $recipient_id)
</pre>
<p>For more complex messages, pass a full event structure, for example:</p>

<pre>    $client-&gt;new_direct_massages_event({
        type =&gt; 'message_create',
        message_create =&gt; {
            target =&gt; { recipient_id =&gt; $user_id },
            message_data =&gt; {
                text =&gt; $text,
                attachment =&gt; {
                    type  =&gt; 'media',
                    media =&gt; { id =&gt; $media-&gt;{id} },
                },
            },
        },
    })
</pre>
<p>&lt;https://developer.twitter.com/en/docs/direct-messages/sending-and-receiving/api-reference/new-message&gt;</p> <h3>invalidate_access_token([ \%args ])</h3>
<p>Calling this method has the same effect as a user revoking access to the application via Twitter settings. The access token/secret pair will no longer be valid.</p>
<p>This method can be called with client that has been initialized with &quot;access_token&quot; and &quot;access_token_secret&quot; attributes, by passing &quot;-token&quot; and &quot;-token_secret&quot; parameters, or by passing &quot;access_token&quot; and &quot;access_token_secret&quot; parameters.</p>

<pre>    $client-&gt;invalidate_access_token;
    $client-&gt;invalidate_access_token({ -token =&gt; $token, -token_secret =&gt; $secret });
    $client-&gt;invalidate_access_token({
        access_token        =&gt; $token,
        access_token_secret =&gt; $secret,
    });
</pre>
<p>Twitter added this method to the API on 2018-09-20.</p>
<p>See &lt;https://developer.twitter.com/en/docs/basics/authentication/api-reference/invalidate_access_token&gt;</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
