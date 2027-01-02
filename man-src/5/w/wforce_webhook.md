---
title: "wforce_webhook(5)"
name: "wforce_webhook"
section: "5"
letter: "w"
url: "/docs/linux/man/5-wforce_webhook/"
description: "wforce_webhook – Documentation for wforce webhook functionality"
---

<p>wforce_webhook – Documentation for wforce webhook functionality</p> <h2>DESCRIPTION</h2>
<p>The <b>wforce</b> daemon supports generating webhooks which run for specific events. The list of supported events, example payload for those events, and the supported configuration keys for those events are documented here. A summary of the custom HTTP(S) POST headers is also included.</p> <h2>WEBHOOK EVENTS</h2>
<p>See <b>wforce.conf(5)</b> for details of the &quot;addWebHook()&quot; configuration setting. The following events are available for generating webhooks:</p>

<p>•report - Runs each time a valid report command is received. The webhook includes the report request payload but not the report response. An example payload for the HTTP post is shown below:</p> <pre>{&quot;remote&quot;: &quot;1.4.3.1&quot;, &quot;success&quot;: false, &quot;policy_reject&quot;:
false, &quot;attrs&quot;: {&quot;cos&quot;: &quot;basic&quot;},
&quot;login&quot;: &quot;webhooktest@foobar.com&quot;, &quot;pwhash&quot;: &quot;1234&quot;,
&quot;t&quot;: 1472718468.412865}</pre> 
<p>•allow - Runs each time a valid allow command is received. The webhook includes the request payload and the response payload. This hook can be filtered on the return value using the &quot;allow_filter&quot; configuration key. An example payload for the HTTP post is shown below:</p> <pre>{&quot;request&quot;: {&quot;remote&quot;: &quot;1.4.3.2&quot;, &quot;success&quot;: false,
&quot;policy_reject&quot;: true, &quot;attrs&quot;: {},
&quot;login&quot;: &quot;webhooktest@foobar.com&quot;, &quot;pwhash&quot;: &quot;1234&quot;,
&quot;t&quot;: 1472718469.827362}, &quot;response&quot;: {&quot;msg&quot;: &quot;&quot;, &quot;status&quot;: 0}}</pre> 
<p>•reset - Runs each time a valid reset command is received. The webhook includes the request payload. An example payload for the HTTP post is shown below:</p> <pre>{&quot;ip&quot;: &quot;1.4.3.3&quot;, &quot;login&quot;: &quot;webhooktest@foobar.com&quot;}</pre> 
<p>•addbl - Runs each time a blacklist entry is added (from Lua or the REST API). The webhook includes the request payload. An example payload for the HTTP post is shown below:</p> <pre>{&quot;key&quot;: &quot;webhooktest@foobar.com&quot;,
&quot;reason&quot;: &quot;Too many different bad password attempts&quot;,
&quot;expire_secs&quot;: 10, &quot;bl_type&quot;: &quot;login_bl&quot;}</pre> 
<p>•delbl - Runs each time a blacklist entry is deleted (from Lua or the REST API). The webhook includes the request payload. An example payload for the HTTP post is shown below:</p> <pre>{&quot;key&quot;: &quot;1.4.3.3:webhooktest@foobar.com&quot;,
&quot;bl_type&quot;: &quot;ip_login_bl&quot;}</pre> 
<p>•addwl - Runs each time a whitelist entry is added (from Lua or the REST API). The webhook includes the request payload. An example payload for the HTTP post is shown below:</p> <pre>{&quot;key&quot;: &quot;webhooktest@foobar.com&quot;,
&quot;reason&quot;: &quot;This user is an admin&quot;,
&quot;expire_secs&quot;: 10, &quot;wl_type&quot;: &quot;login_wl&quot;}</pre> 
<p>•delwl - Runs each time a whitelist entry is deleted (from Lua or the REST API). The webhook includes the request payload. An example payload for the HTTP post is shown below:</p> <pre>{&quot;key&quot;: &quot;1.4.3.3:webhooktest@foobar.com&quot;,
&quot;wl_type&quot;: &quot;ip_login_wl&quot;}</pre> 
<p>•expirebl - Runs each time a blacklist entry is expired. An example payload for the HTTP post is shown below:</p> <pre>{&quot;key&quot;: &quot;webhooktest@foobar.com&quot;, &quot;bl_type&quot;: &quot;login_bl&quot;}</pre> 
<p>•expirewl - Runs each time a whitelist entry is expired. An example payload for the HTTP post is shown below:</p> <pre>{&quot;key&quot;: &quot;webhooktest@foobar.com&quot;, &quot;wl_type&quot;: &quot;login_wl&quot;}</pre> <h2>CUSTOM WEBHOOKS</h2>
<p>See <b>wforce.conf(5)</b> for details of the &quot;addCustomWebHook()&quot; configuration setting. This enables custom webhooks to be generated from Lua.</p> <h2>WEBHOOK CONFIGURATION KEYS</h2>
<p>See <b>wforce.conf(5)</b> for details of the &quot;addWebHook()&quot; configuration setting. The following configuration keys can be used for all events:</p>

<p>•url - The URL that the webhook should POST to. You can add date macros into the URL that will be substituted when the hook is run. The following macros are supported: %{YYYY}, %{MM}, %{dd}. Supports http and https, for example:</p> <pre>config_key[&quot;url&quot;] = &quot;https://example.com/foo&quot;
config_key[&quot;url&quot;] = &quot;https://example.com/foo/logstash-%{YYYY}-${MM}-%{dd}&quot;</pre> 
<p>•secret - A string that is used to generate the Hmac digest for the X-Wforce-Signature header. Should be unique for each webhook, so that the remote web server can verify the digest as being authentic. For example:</p> <pre>config_key[&quot;secret&quot;] = &quot;12345&quot;</pre> 
<p>•num_conns - This configuration key is now deprecated - setting it will have no effect. Use &quot;setNumWebHookConnsPerThread()&quot; configuration setting instead (see <b>wforce.conf(5)</b>).</p>

<p>•basic-auth - Adds an Authorization header to Webhooks, for servers which expect Basic Authentication. The username and password are provided as &quot;user:pass&quot;. For example</p> <pre>config_key[&quot;basic-auth&quot;] = &quot;wforce:super&quot;</pre> 
<p>•api-key - Adds an X-API-Key header to Webhooks, for servers that expect such a header for Authorization. For example:</p> <pre>config_key[&quot;api-key&quot;] = &quot;myapikeysecret&quot;</pre> 
<p>•kafka - When this is set to &quot;true&quot; then the webhook will be sent with a Content-Type of &quot;application/vnd.kafka.json.v2+json&quot; and the json will be wrapped according to the Kafka REST Proxy requirements (<i></i> &lt;https://docs.confluent.io/current/kafka-rest/api.html&gt;). The webhook &quot;url&quot; config key should be set to the correct topic, e.g. &quot;http://kafka-rest:8082/topics/foo&quot; for the topic named &quot;foo&quot;.</p>
<p>The following configuration keys are custom to specific events:</p>

<p>•allow_filter - Filters allow webhooks based on the allow response status. If not specified, the webhook runs for all allow events. Possible values are: &quot;reject&quot;, &quot;allow&quot; and &quot;tarpit&quot;. The values are OR’d together, so specifying all values will have the same effect as not specifying allow_filter. For example:</p> <pre>config_key[&quot;allow_filter&quot;] = &quot;allow reject&quot;
config_key[&quot;allow_filter&quot;] = &quot;tarpit allow&quot;
config_key[&quot;allow_filter&quot;] = &quot;reject&quot;</pre> 
<p>•content-type - Only custom webhooks can set a custom content-type. Doing so will set the HTTP Content-Type header to the value specified in this key, so ensure it is a valid MIME Content-Type. For example:</p> <pre>config_key[&quot;content-type&quot;] = &quot;text/plain&quot;</pre> <h2>WEBHOOK CUSTOM HTTP HEADERS</h2>
<p>The following custom headers will be added to the POST request for each event:</p>

<p>•X-Wforce-Event - The name of the event, e.g. &quot;report&quot;</p>

<p>•X-Wforce-HookID - The ID of the WebHook (use &quot;showWebHooks()&quot; in the console to see the list of IDs.</p>

<p>•X-Wforce-Signature - If the &quot;secret&quot; configuration key is specified, this header will contain a base64-encoded HMAC-SHA256 digest of the POST body.</p>

<p>•X-Wforce-Delivery - A unique ID for this webhook.</p> <h2>WEBHOOK HTTP CONTENT-TYPE HEADER</h2>
<p>The HTTP Content-Type header defaults to application/json, and cannot be changed for normal webhooks. Custom webhooks however can change it using the &quot;content-type&quot; configuration key.</p> <h2>FILES</h2>
<p><b>/etc/wforce.conf</b></p> <h2>SEE ALSO</h2>
<p>wforce(1) wforce_webhook(5) wforce_api(7)</p> <h2>AUTHOR</h2>
<p>Open-Xchange 2018</p>
