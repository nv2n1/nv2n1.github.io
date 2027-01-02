---
title: "LWP::Authen::OAuth2::Overview(3)"
name: "lwp-authen-oauth2-overview"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-authen-oauth2-overview/"
description: "LWP::Authen::OAuth2::Overview – Overview of accessing OAuth2 APIs with LWP::Authen::OAuth2"
---

<p>LWP::Authen::OAuth2::Overview – Overview of accessing OAuth2 APIs with LWP::Authen::OAuth2</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>NAME</h2>
<p>LWP::Authen::OAuth2::Overview - Overview of accessing OAuth2 APIs with LWP::Authen::OAuth2</p> <h2>Introduction</h2>
<p>This attempts to be the document that I wished existed when I first tried to access an API that used OAuth 2 for authentication. It explains what OAuth 2 is, how it works, what you need to know to use it, and how LWP::Authen::OAuth2 tries to make that easier. It hopefully also explains this in a way which will help you read documentation written by other people who assume that you have this knowledge.</p>
<p>Feel free to read as much or little of this document as makes sense for you. It is not actually designed to be read in a single sitting.</p>
<p>Since part of the purpose of this document is to familiarize you with the jargon that you're likely to encounter, all terms commonly used in discussions of OAuth 2 with a specific meaning are <i>highlighted</i>. Terms will hopefully be clear from context, but all highlighted terms are explained in the &quot;Terminology&quot; section.</p> <h2>The Purpose of OAuth 2</h2>
<p>OAuth 2 makes it easy for large <i>service provider</i>s to write many APIs that <i>user</i>s can securely authorize third party <i>consumer</i>s to use on their behalf. Everything good (and bad!) about the specification comes from this fact.</p>
<p>It therefore specifies an authorization handshake through which permissions are set up, and then a message signing procedure through which you can then access the API. Well, actually it specifies many variations of the authorization handshake, and multiple possible signing procedures, because large organizations run into a lot of use cases and try to cover them all. But conceptually they are all fundamentally similar, and so have been lumped together in one monster spec.</p> <h2>The Purpose of LWP::Authen::OAuth2</h2>
<p>LWP::Authen::OAuth2 exists to help Perl programmers who want to be a <i>consumer</i> of an API protected by OAuth 2 to construct and make all of the necessary requests to the <i>service provider</i> that you need to make. You will still need to set up your relationship with the <i>service provider</i>, build your user interaction, manage private data (hooks are provided to make that straightforward), and figure out how to use the API.</p>
<p>If that does not sound like it will make your life easier, then this module is not intended for you.</p>
<p>If you are not a <i>consumer</i>, this module is <b>definitely</b> not intended for you. (Though this document may still be helpful.)</p> <h2>The Basic OAuth 2 Handshake</h2>
<p>OAuth 2 allows a <i>user</i> to tell a <i>service provider</i> that a <i>consumer</i> should be allowed to access the <i>user</i>'s data through an API. This permissioning happens through the following handshake.</p>
<p>The <i>consumer</i> sends the <i>user</i> to an <i>authorization_url</i> managed by the <i>service provider</i>. The <i>service provider</i> tells the <i>user</i> that the <i>consumer</i> wants access to that account and asks if this is OK. The <i>user</i> confirms that it is, and is sent back to the <i>consumer</i> with proof of the conversation. The <i>consumer</i> presents that proof to the <i>service provider</i> along with proof that it actually is the <i>consumer</i>, and is granted tokens that will act like keys to the <i>user</i>'s account. After that the <i>consumer</i> can use said tokens to access the API which is protected by OAuth 2.</p>
<p>All variations of OAuth 2 follow this basic pattern. A large number of the details can and do vary widely. For example JavaScript applications that want to make AJAX calls use a different kind of proof. Applications installed on devices without web browsers will pass information to/from the user in different ways. And each <i>service provider</i> is free to do many, many things differently. The specification tries to document commonalities in what different companies are doing, but does not mandate that they all do the same thing.</p>
<p>(This sort of complexity is inevitable from a specification that tries to make the lives of large <i>service provider</i>s easy, and the lives of <i>consumer</i>s possible.)</p> <h2>Becoming a Consumer</h2>
<p>If you want to access an OAuth 2 protected API, you need to become a <i>consumer</i>. Here are the necessary steps, in the order that things happen in.</p>
<dl> 
<dt>Register with the <i>service provider</i></dt> 
<dd>You cannot access a <i>service provider</i> without them knowing who you are. After you go through their process, at a minimum you will get a public <i>client_id</i>, a private <i>client_secret</i>, and have agreed on one or more <i>redirect_uri</i>s that the <i>user</i> can use to deliver an <i>authorization code</i> back to you. (That is not the only kind of proof that the <i>user</i> can be given for the <i>consumer</i>, but it is probably the only one that makes sense for a Perl <i>consumer</i>.) <p>The <i>redirect_uri</i> is often a &quot;https:///...&quot; URL under your control. You also are likely to have had to tell the <i>service provider</i> about what type of software you're writing (webserver, command line, etc). This determines your <i>client type</i>. They may call this a scenario, or <i>flow</i>, or something else.</p> <p>You will also need information about the <i>service provider</i>. Specifically you will need to know their <i>Authorization Endpoint</i> and <i>Token Endpoint</i>. They hopefully also have useful documentation about things like their APIs.</p> <p>LWP::Authen::OAuth2 is not directly involved in this step.</p> <p>If a LWP::Authen::OAuth2::ServiceProvider::Foo class exists, it should already have the <i>service provider</i> specific information, and probably has summarized documentation that may make this smoother. If you're really lucky, there will be a CPAN module (or modules) for the API (or APIs) that you want to use. If those do not exist, please consider creating them.</p> <p>If no such classes exist, you can still use the module. Just pass the necessary <i>service provider</i> facts in your call to &quot;LWP::Authen::OAuth2-&gt;new(...)&quot; and an appropriate LWP::Authen::OAuth2::ServiceProvider will be created for you on the fly.</p> </dd> 
<dt>Decide how to store sensitive information</dt> 
<dd>All of the data shared between you and the <i>service provider</i> has to be stored on your end. This includes tokens that will let you access private information for the <i>user</i>. You need to be able to securely store and access these. <p>LWP::Authen::OAuth2 does not address this, beyond providing hooks that you are free to use as you see fit.</p> </dd> 
<dt>Build interaction asking for <i>user</i> permission</dt> 
<dd>You need to have some way of convincing the <i>user</i> that they want to give you permission, ending in giving them an <i>authorization_url</i> which sends them off to the <i>service provider</i> to authorize access. This interaction can range from a trivial conversation with yourself if you are the only <i>user</i> you will be handling, to a carefully thought through sales pitch if you are trying to get members of the public to sign up. <p>LWP::Authen::OAuth2 helps you build that URL. The rest is up to you.</p> </dd> 
<dt>Build interaction receiving your <i>authorization code</i></dt> 
<dd>When the <i>user</i> finishes their interaction with the <i>service provider</i>, if the <i>service provider</i> is sure that they know where to send the user (they know your <i>client_id</i>, your <i>redirect_uri</i> makes sense to them) then they will be sent to the <i>redirect_uri</i> to pass information back to you. <p>If you succeeded, you will receive a <i>code</i> in some way. For instance if your <i>redirect_uri</i> is a URL, it will have a get parameter named &quot;code&quot;.</p> <p>You could get an &quot;error&quot; parameter back instead. See RFC 6749 &lt;http://tools.ietf.org/html/rfc6749#section-4.1.2.1&gt; for a list of the possible errors. Note that there are possible optional fields with extra detail. I would not advise optimism about their presence.</p> <p>LWP::Authen::OAuth2 is not involved with this.</p> </dd> 
<dt>Request tokens</dt> 
<dd>Once you have that <i>code</i> you are supposed to immediately trade it in for tokens. LWP::Authen::OAuth2 provides the &quot;request_tokens&quot; method to do this for you. Should you not actually get tokens, then the &quot;request_tokens&quot; method will trigger an error. <p><b>NOTE</b> that the <i>code</i> cannot be expected to work more than once. Nor can you expect the <i>service provider</i> to repeatedly hand out working <i>code</i>s for the same permission. (The qualifier &quot;working&quot; matters.) Being told this will hopefully let you avoid a painful debugging session that I did not enjoy.</p> </dd> 
<dt>Save and pass around tokens (maybe)</dt> 
<dd>If you will need access to information in multiple locations (for instance on several different web pages), then you are responsible for saving and retrieving those tokens for future use. LWP::Authen::OAuth2 makes it easy to serialize/deserialize tokens, and has hooks for when they change, but leaves this step up to you.</dd> 
<dt>Access the API</dt> 
<dd>LWP::Authen::OAuth2 takes care of signing your API requests. What requests you need to actually make are between you and the <i>service provider</i>. With luck there will be documentation to help you figure it out, and if you are really lucky that will be reasonably accurate.</dd> 
<dt>Refresh access tokens (maybe)</dt> 
<dd>The <i>access token</i> that is used to sign requests will only work for a limited time. If you were given a <i>request token</i>, that can be used to request another <i>access token</i> at any time. Which raises the possibility that you make a request, it fails because the <i>access token</i> expired, you refresh it, then need to retry your request. <p>LWP::Authen::OAuth2 will perform this refresh/retry logic for you automatically if possible, and provides a hook for you to know to save the updated token data.</p> <p>Some <i>client type</i>s are not expected to use this pattern. You are only given an <i>access token</i> and are expected to send the user through the handshake again when that expires. The second time through the redirect on the <i>service provider</i>'s side is immediate, so the user experience should be seamless. However LWP::Authen::OAuth2 does not try to automate that logic. But &quot;$oauth2-&gt;should_refresh&quot; can let you know when it is time to send the user through, and &quot;$oauth2-&gt;can_refresh_tokens&quot; will let you know whether automatic refreshing is available.</p> <p>Note that even if it is available, retry success is not guaranteed. The <i>user</i> may revoke your access, the <i>service provider</i> may decide you are a suspicious character, there may have been a service outage, etc. LWP::Authen::OAuth2 will throw errors on these error conditions, handling them is up to you.</p> </dd>
</dl> <h2>Terminology</h2>
<p>This section is intended to be used in one of two ways.</p>
<p>The first option is that you can start reading someone else's documentation and then refer back to here every time you run across a term that you do not immediately understand.</p>
<p>The second option is that you can read this section straight through for a reasonably detailed explanation of the OAuth 2 protocol, with all terms explained. In fact if you choose this option, you will find it explained in more detail than you need to be a successful <i>consumer</i>.</p>
<p>However if you use it in the second way, please be advised that this does not try to be a complete and exact explanation of the specification. In particular the specification requires specific error handling from the service provider that I have glossed over, and allows for extra types of requests that I also glossed over. (Particularly the bit about how any <i>service provider</i> at any time can add any new method that they want so long as they invent a new <i>grant_type</i> for it.)</p>
<dl> 
<dt>consumer</dt> 
<dd>The <i>consumer</i> is the one who needs to be authorized by OAuth 2 to be able to &quot;consume&quot; an API. If you're reading this document, that's likely to be you.</dd> 
<dt>client</dt> 
<dd>The software on the <i>consumer</i>'s side which actually will access the API. From a <i>consumer</i>'s point of view, a <i>consumer</i> and the <i>client</i> are usually the same thing. But, in fact, a single <i>consumer</i> may actually write multiple <i>client</i>s. And if one is a web application while another is a command line program, the differences can matter to how OAuth 2 will work. <p>Where I have a choice in this document I say <i>consumer</i> rather than <i>client</i> because that term is less likely overloaded in most organizations.</p> </dd> 
<dt>user</dt> 
<dd>The <i>user</i> is the entity (person or company) who wishes to let the <i>consumer</i> access their account.</dd> 
<dt>Resource Owner</dt> 
<dd>What the OAuth 2 specification calls the <i>user</i>, to focus attention on the fact that they own the data which will get accessed. <p>I chose to say <i>user</i> instead of <i>Resource Owner</i> because that is my best guess as to what the <i>consumer</i> is most likely to already call them.</p> </dd> 
<dt>service provider</dt> 
<dd>The <i>service provider</i> is the one which hosts the account, restricts access and offers the API. For example, Google.</dd> 
<dt>Resource Server</dt> 
<dd>In the OAuth 2 specification, this is the service run by the <i>service provider</i> which hosts provides an API to the user's data. The name has deliberate symmetry with <i>Resource Owner</i>.</dd> 
<dt>Authorization Server</dt> 
<dd>In the OAuth 2 specification, this is the service run by the <i>service provider</i> which is responsible for granting access to the <i>Resource Server</i>. <p>The <i>consumer</i> does not need to care about this distinction, but it exposes an important fact about how the <i>service provider</i> is likely to be structured internally. You typically will have one team that is responsible for granting access, tracking down <i>client</i>s that seem abusive, and so on. And then many teams are free to create useful stuff and write APIs around them, with authorization offloaded to the first team.</p> <p>As a <i>consumer</i>, you will make API requests to the <i>Resource Server</i> signed with proof of auhorization from the <i>Authorization Server</i>, the <i>Resource Server</i> will confirm authorization with the <i>Authorization Server</i>, and then the <i>Resource Server</i> will do whatever it was asked to do.</p> <p>Organizing internal responsibilities in this manner makes it easier for many independent teams in a large company to write public APIs.</p> </dd> 
<dt>client type</dt> 
<dd>The <i>service provider</i> internally tags each <i>client</i> with a <i>client type</i> which tells it something about what environment it is in, and how it interacts with the <i>user</i>. Are are the basic types listed in RFC 6749 &lt;http://tools.ietf.org/html/rfc6749#section-2.1&gt;:</dd>
</dl> <dl> 
<dt>web application</dt> 
<dd>Runs on a web server. Is expected to keep secrets. Likely to be appropriate for a Perl <i>client</i>.</dd> 
<dt>user-agent-based application</dt> 
<dd>JavaScript application running in a browser that wants to make AJAX calls. Can't keep secrets. Does not make sense for A Perl <i>client</i>.</dd> 
<dt>native application</dt> 
<dd>Application installed on a <i>user</i>'s machine. Can't keep secrets. Possibly appropriate for a Perl <i>client</i>.</dd>
</dl> <p>Of course all of this is up to the <i>service provider</i>. For example at the time of this writing, Google documents no less than six <i>client type</i>s at &lt;https://developers.google.com/accounts/docs/OAuth2&gt;, none of which have been given the above names. (They also call them &quot;Scenarios&quot; rather than <i>client type</i>.) They rename the top two, split <i>native application</i> into two based on whether your application controls a browser, and add two new ones.</p> <dl> 
<dt>flow</dt> 
<dd>Your <i>flow</i> is the sequence and methods of interactions that set up authorization. The <i>flow</i> depends on your <i>service provider</i> and <i>client type</i>. For example the <i>service provider</i> might redirect the <i>user</i> to a URL controlled by a web application, while instead for a native application the user is told to cut and paste a code somewhere. <p>Despite <i>flow</i> being more common terminology in OAuth 2, <i>client type</i> is more self-explanatory, so I've generally gone with that instead.</p> </dd> 
<dt>client_id</dt> 
<dd>The <i>client_id</i> is a public ID that tells the <i>service provider</i> about the <i>client</i> that is accessing it. That is, it says both who the <i>consumer</i> is, and what the <i>client type</i> is. Being public, the <i>client_id</i> can be shared with the <i>user</i>. The details of how this is assigned are between the <i>consumer</i> and the <i>service provider</i>.</dd> 
<dt>client_secret</dt> 
<dd>The <i>client_secret</i> is a somewhat private piece of information that the <i>consumer</i> can pass to the <i>service provider</i> to prove that the request really comes from the <i>consumer</i>. How much this is trusted, and how it is used, will depend on the <i>client type</i> and <i>service provider</i>.</dd> 
<dt>redirect_uri</dt> 
<dd>The <i>service provider</i> needs a way to tell the <i>user</i> how to pass information back to the <i>consumer</i> in a secure way. That is provided by the <i>redirect_uri</i> which can be anything from a &quot;https://...&quot; URL that the <i>consumer</i> controls to an instruction that lets the <i>service provider</i> know that it should tell the <i>user</i> to cut and paste some information. <p>It is up to the <i>service provider</i> what values of are acceptable for the <i>redirect_uri</i>, and whether it is a piece of information that is remembered or passed in during the authorization process.</p> </dd> 
<dt>state</dt> 
<dd>The <i>state</i> is an optional piece of information that can be created by the <i>consumer</i> then added to all requests as an extra piece of protection against forgery. (You are supposed to create a random piece of information for each request, then check that you get it back.) In the OAuth 2 specification it is optional, but recommended. Depending on the combination of your <i>service provider</i> and <i>client type</i>, it may be required.</dd> 
<dt>scope</dt> 
<dd>The <i>scope</i> describes what permissions are to be granted. To get multiple permissions, you need to join the permissions requested with spaces. Everything else is up to the <i>service provider</i>. <p>Inside of the <i>service provider</i>, what likely happens is that the team which runs a given <i>Resource Server</i> tells the team running the <i>Authorization Server</i> what permissions to their API should be called. And then the <i>Authorization Server</i> can limit a given <i>consumer</i> to just the APIs that the <i>user</i> authorized them for.</p> </dd> 
<dt>Authorization Endpoint</dt> 
<dd>The <i>Authorization Endpoint</i> is the URL provided by the <i>service provider</i> for the purpose of sending requests to authorize the <i>consumer</i> to access the <i>user</i>'s account. This is part of the <i>Authorization Server</i>.</dd> 
<dt>response_type</dt> 
<dd>The <i>response_type</i> tells the <i>service provider</i> what kind of information it is supposed to pass back. I am not aware of a case where a Perl <i>client</i> could usefully use any value other than &quot;code&quot;. However there are <i>flow</i>s where other things happen. For example the <i>flow</i> for the <i>user-agent-based application</i> <i>client type</i> uses a <i>response_type</i> of <i>token</i>. <p>While the field is not very useful for Perl <i>client</i>s, it is required in the specification. So you have to pass it.</p> </dd> 
<dt>authorization_url</dt> 
<dd>This is the URL on the <i>service provider</i>'s website that the <i>user</i> goes to in order to let the <i>service provider</i> know what authorization is being requested. <p>It is constructed as the <i>Authorization Endpoint</i> with get parameters added for the <i>response_type</i>, <i>client_id</i>, and optionally <i>state</i>. The specification mentions both <i>redirect_uri</i> and <i>scope</i> but does not actually mandate that they be accepted or required. However they may be. And, of course, a given service provider can add more parameters at will, and require (or not) different things by <i>client type</i>.</p> <p>An example URL for Google complete with optional extensions is &lt;https://accounts.google.com/o/oauth2/auth?scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.email+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.profile&amp;state=%2Fprofile&amp;redirect_uri=https%3A%2F%2Foauth2-login-demo.appspot.com%2Fcode&amp;response_type=code&amp;client_id=812741506391.apps.googleusercontent.com&amp;approval_prompt=force&gt;</p> <p>In LWP::Authen::OAuth2 the &quot;authorization_url&quot; method constructs this URL. If your request needs to include the <i>state</i>, <i>scope</i>, or any <i>service provider</i> specific parameter, you need to pass those as parameters. The others are usefully defaulted from the service provider and object.</p> </dd> 
<dt>(authorization) code</dt> 
<dd>If the <i>response_type</i> is set to &quot;code&quot; (which should be the case), then on success the <i>service provider</i> will generate a one use <i>authorization code</i> to give to the user to take back to the <i>consumer</i>. Depending on the <i>flow</i> this could happen with no effort on the part of the <i>user</i>. For example the <i>user</i> can be redirected to the <i>redirect_uri</i> with the <i>code</i> passed as a get parameter. The web server would then pick these up, finish the handshake, and then redirect the user elsewhere. <p>In all interactions where it is passed it is simply called the <i>code</i>. But it is described in one interaction as an <i>authorization_code</i>.</p> </dd> 
<dt>Token Endpoint</dt> 
<dd>The <i>Token Endpoint</i> is the URL provided by the <i>service provider</i> for the purpose of sending requests from the <i>consumer</i> to get tokens allowing access to the <i>user</i>'s account.</dd> 
<dt>grant_type</dt> 
<dd>The <i>grant_type</i> is the type of grant you expected to get based on the <i>response_type</i> requested in the <i>authorization_url</i>. For a <i>response_type</i> of &quot;code&quot; (which is almost certainly what will be used with any <i>consumer</i> written in Perl), the <i>grant_type</i> has to be &quot;authorization_code&quot;. If they were being consistent, then that would be <i>code</i> like it is everywhere else, but that's what the spec says. <p>We will later encounter the <i>grant_type</i> &quot;refresh_token&quot;. The specification includes potential requests that can be in a <i>flow</i> that might prove useful. However you are only likely to encounter that if you are subclassing LWP::Authen::OAuth2::ServiceProvider. In that case you will hopefully discover the applicability and details of those <i>grant_type</i>s from the <i>service provider</i>'s documentation.</p> </dd> 
<dt>Access Token Request</dt> 
<dd>Once the <i>consumer</i> has a <i>code</i> the consumer can submit an <i>Access Token Request</i> by sending a POST request to the <i>Token Endpoint</i> with the <i>grant_type</i>, <i>code</i>, <i>client_id</i>, <i>client_secret</i>, <i>redirect_uri</i> and (if in the authorization code) the <i>state</i>. Your <i>service provider</i> can also require you to authenticate in any further way that they please. You will get back a JSON response. <p>An example request might look like this:</p>  <pre>    POST /o/oauth2/token HTTP/1.1
    Host: accounts.google.com
    Content-Type: application/x-www-form-urlencoded
    
    code=4/P7q7W91a-oMsCeLvIaQm6bTrgtp7&amp;
    client_id=8819981768.apps.googleusercontent.com&amp;
    client_secret={client_secret}&amp;
    redirect_uri=https://oauth2-login-demo.appspot.com/code&amp;
    grant_type=authorization_code
    </pre> <p>and the response if you're lucky will look something like:</p>  <pre>    HTTP/1.1 200 OK
    Content-Type: application/json;charset=UTF-8
    Cache-Control: no-store
    Pragma: no-cache
    
    {
      &quot;access_token&quot;:&quot;1/fFAGRNJru1FTz70BzhT3Zg&quot;,
      &quot;expires_in&quot;:3920,
      &quot;token_type&quot;:&quot;Bearer&quot;,
      &quot;refresh_token&quot;:&quot;1/xEoDL4iW3cxlI7yDbSRFYNG01kVKM2C-259HOF2aQbI&quot;
    }
    </pre> <p>or if you're unlucky, maybe like this:</p>  <pre>    HTTP/1.1 200 OK
    Content-Type: application/json;charset=UTF-8
    Cache-Control: no-store
    Pragma: no-cache
    
    {
      &quot;error&quot;:&quot;invalid_grant&quot;
    }
    </pre> <p>Success is up to the <i>service provider</i> which can decide not to give you tokens for any reason that they want, including that you asked twice, they think the <i>user</i> might be compromised, they don't like the <i>client</i>, or the phase of the Moon. (I am not aware of any <i>service provider</i> that makes failure depend on the phase of the Moon, but the others are not made up.)</p> <p>The &quot;request_tokens&quot; method of LWP::Authen::OAuth2 will make this request for you, read the JSON and create the token or tokens. If you passed in a &quot;save_tokens&quot; callback in constructing your object, that will be called for you to store the tokens. On future API calls you can retrieve that to skip the handshake if possible.</p> </dd> 
<dt>token_type</dt> 
<dd>The <i>token_type</i> is a case insensitive description of the type of token that you could be given. In theory there is a finite list of types that you could encounter. In practice <i>service provider</i>s can add more at any time, either intentionally or unintentionally by failing to correctly implement the one that they claimed to have created. <p>See LWP::Authen::OAuth2::AccessToken for advice on how to add support for a new or incorrectly implemented <i>token_type</i>.</p> </dd> 
<dt>expires_in</dt> 
<dd>The number of seconds until you will need a new token because the old one should have expired. LWP::Authen::OAuth2 provides the &quot;should_refresh&quot; method to let you know when you need that new token. (It actually starts returning true slightly early to avoid problems if clocks are not synchronized, or you begin a series of operations.)</dd> 
<dt>access_token</dt> 
<dd>An <i>access_token</i> is a temporary token that gives the <i>consumer</i> access to the <i>user</i>'s data in the <i>service provider</i>'s system. In the above response the &quot;access_token&quot; is the value of the token, &quot;expires_in&quot; is the number of seconds it is good for in theory (practice tends to be close but not always exact), and &quot;token_type&quot; specifies how it is supposed to be used. <p>Once the authorization handshake is completed, if the <i>access_token</i> has a supported <i>token_type</i>. then LWP::Authen::OAuth2 will automatically sign any requests for you.</p> </dd> 
<dt>Bearer token</dt> 
<dd>If the <i>token_type</i> is &quot;bearer&quot; (case insensitive), then you should have a <i>bearer token</i> as described by RFC 6750 &lt;http://tools.ietf.org/html/rfc6750&gt;. For as long as the token is good, any request signed with it is authorized. Signing is as simple as sending an https request with a header of:  <pre>    Authorization: Bearer 1/fFAGRNJru1FTz70BzhT3Zg
    </pre> <p>You can also sign by passing &quot;access_token=...&quot; as a post or get parameter, though the specification recommends against using a get parameter. If you are using LWP::Authen::OAuth2, then it is signed with the header.</p> </dd> 
<dt>refresh_token</dt> 
<dd>The above example also included a <i>refresh_token</i>. If you were given one, you can use it later to ask for a refreshed <i>access_token</i>. Whether you get one is up to your <i>service provider</i>, who is likely to decide that based on your <i>client_type</i>.</dd> 
<dt>Refresh Access Token</dt> 
<dd>If you have a <i>refresh_token</i>, you can at any time send a <i>Refresh Access Token</i> request. This is a POST to the <i>Token Endpoint</i> with the <i>refresh_token</i>, <i>client_id</i> and <i>client_secret</i> arguments. You also have to send a <i>grant_type</i> of &quot;refresh_token&quot;. <p>Thus in the above case we'd send</p>  <pre>    POST /o/oauth2/token HTTP/1.1
    Host: accounts.google.com
    Content-Type: application/x-www-form-urlencoded
    
    refresh_token=1/xEoDL4iW3cxlI7yDbSRFYNG01kVKM2C-259HOF2aQbI&amp;
    client_id=8819981768.apps.googleusercontent.com&amp;
    client_secret={client_secret}&amp;
    grant_type=refresh_token
    </pre> <p>and if lucky could get a response like</p>  <pre>    HTTP/1.1 200 OK
    Content-Type: application/json;charset=UTF-8
    Cache-Control: no-store
    Pragma: no-cache
    
    {
      &quot;access_token&quot;:&quot;ya29.AHES6ZSiArSow0zeKokajrri5gMBpGc6Sq&quot;,
      &quot;expires_in&quot;:3600,
      &quot;token_type&quot;:&quot;Bearer&quot;,
    }
    </pre> <p>and if unlucky could get an error as before.</p> <p>In LWP::Authen::OAuth2 this request is made for you transparently behind the scenes if possible. If you're curious when, look in the source for the &quot;refresh_access_token&quot; method. There are also optional callbacks that you can pass to let you save the tokens, or hijack the refresh method for your own purposes. (Such as making sure that only one process tries to refresh tokens even though many are accessing it.)</p> <p>But note that not all <i>flow</i>s offer a <i>refresh_token</i>. If you're on one of those <i>flow</i>s then you need to send the <i>user</i> back to the <i>service provider</i> for authorization renewal. From the <i>user</i>'s point of view this is likely to be painless because it will be done with transparent redirects. But the <i>consumer</i> needs to be aware of it.</p> </dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Ben Tilly, &lt;btilly at gmail.com&gt;</li> <li>Thomas Klausner &lt;domm@plix.at&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2022 by Ben Tilly, Rent.com, Thomas Klausner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
