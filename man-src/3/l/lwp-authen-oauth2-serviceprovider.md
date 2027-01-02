---
title: "LWP::Authen::OAuth2::ServiceProvider(3)"
name: "lwp-authen-oauth2-serviceprovider"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-authen-oauth2-serviceprovider/"
description: "LWP::Authen::OAuth2::ServiceProvider – ServiceProvider base class"
---

<p>LWP::Authen::OAuth2::ServiceProvider – ServiceProvider base class</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<p>This is a base module for representing an OAuth 2 service provider. It is implicitly constructed from the parameters to "LWP::Authen::OAuth2-&gt;new", and is automatically delegated to when needed.</p><p>The first way to try to specify the service provider is with the parameters "service_provider" and possibly "client_type":</p><pre><code>    LWP::Authen::OAuth2-&gt;new(
        ...
        service_provider =&gt; "Foo",
        client_type =&gt; "bar", # optional
        ...
    );</code></pre><p>The first parameter will cause LWP::Authen::OAuth2::ServiceProvider to look for either "LWP::Authen::OAuth2::ServiceProvider::Foo", or if that is not found, for "Foo". (If neither is present, an exception will be thrown.) The second parameter will be passed to that module which can choose to customize the service provider behavior based on the client_type.</p><p>The other way to specify the service provider is by passing in sufficient parameters to create a custom one on the fly:</p><pre><code>    LWP::Authen::OAuth2-&gt;new(
        ...
        authorization_endpoint =&gt; $authorization_endpoint,
        token_endpoint =&gt; $token_endpoint,
        # These are optional but let you get the typo checks of strict mode
        authorization_required_params =&gt; [...],
        authorization_optional_params =&gt; [...],
        ...
    );</code></pre><p>See LWP::Authen::OAuth2::Overview if you are uncertain how to figure out the Authorization Endpoint and Token Endpoint from the service provider's documentation.</p><h2>KNOWN SERVICE PROVIDERS</h2>
<p>The following service providers are provided in this distribution, with hopefully useful configuration and documentation:</p>
<dl> 
<dt>LWP::Authen::OAuth2::ServiceProvider::Dwolla</dt> 
 
<dt>LWP::Authen::OAuth2::ServiceProvider::Google</dt> 
 
<dt>LWP::Authen::OAuth2::ServiceProvider::Line</dt> 
 
<dt>LWP::Authen::OAuth2::ServiceProvider::Strava</dt> 
 
<dt>LWP::Authen::OAuth2::ServiceProvider::Withings</dt> 
 
<dt>LWP::Authen::OAuth2::ServiceProvider::Yahoo</dt> 

</dl> <h2>SUBCLASSING</h2>
<p>Support for new service providers can be added with subclasses. To do that it is useful to understand how things get delegated under the hood.</p>
<p>First LWP::Authen::OAuth2 asks LWP::Authen::OAuth2::ServiceProvider to construct a service provider. Based on the &quot;service_provider&quot; argument, it figures out that it needs to load and use your base class. A service provider might need different behaviors for different client types. You are free to take the client type and dynamically decide which subclass of yours will be loaded instead to get the correct flow. Should your subclass need to, it can decide that that a subclass of LWP::Authen::OAuth2 should be used that actually knows about request types that are specific to your service provider. Hopefully most service providers do not need this, but some do.</p>
<p>For all of the potential complexity that is supported, <b>most</b> service provider subclasses should be simple. Just state what fields differ from the specification for specific requests and client types, then include documentation. However even crazy service providers should be supportable.</p>
<p>Here are the methods that were designed to be useful to override. See the source if you have a need that none of these address. But if you can do what you need to do through these, please do.</p>
<dl> 
<dt>&quot;authorization_endpoint&quot;</dt> 
<dd>Takes no arguments, returns the URL for the Authorization Endpoint for the service provider. Your subclass cannot function without this.</dd> 
<dt>&quot;token_endpoint&quot;</dt> 
<dd>Takes no arguments, returns the URL for the Token Endpoint for the service provider. Your subclass cannot function without this.</dd> 
<dt>&quot;client_type_class&quot;</dt> 
<dd>This method receives your class name and the passed in &quot;client_type&quot;. It is supposed to make sure that the class that handles that &quot;client_type&quot; is loaded, and then return it. This lets you handle service providers with different behavior for different types of clients. <p>The base implementation just returns your class name.</p> <p>If the programmer does not pass an explicit &quot;client_type&quot; the value that is passed in is &quot;default&quot;. So that should be mapped to a reasonable client type. This likely is something along the line of &quot;webserver&quot;. That way your module can be used without specifying a &quot;client_type&quot;.</p> </dd> 
<dt>&quot;init&quot;</dt> 
<dd>After &quot;new&quot; has figured out the right class to load, it immediately calls &quot;$self-e&lt;gt&quot;init($opts)&gt; with $opts being a hashref of all options passed to &quot;LWP::Authen::OAuth2-&gt;new(...)&quot; that were not consumed in figuring out the service provider. This method can then extract any parameters that it wants to before anything else happens. <p>If you only want to require/allow a few parameters to be extracted into the service provider object, then there is no need to write your own &quot;init&quot;. But if you want additional logic depending on passed in parameters, you can.</p> <p>To consume options and copy them to $self please use the following methods:</p>  <pre>    $self-&gt;copy_option($opts, $required_field);
    $self-&gt;copy_option($opts, $optional_field, $default);
    </pre> <p>If you want to consume options and return them as values instead:</p>  <pre>    my $value1 = $self-&gt;extract_option($opts, $required_field);
    my $value2 = $self-&gt;extract_option($opts, $optional_field, $default);
    </pre> <p>These methods delete from the hash, so do not try to consume an option twice.</p> </dd> 
<dt>&quot;required_init&quot;</dt> 
<dd>The parameters that must be passed into &quot;LWP::Authen::OAuth2-&gt;new(...)&quot; to initialize the service provider object. The default required parameters are &quot;client_id&quot; and &quot;client_secret&quot;, which in turn get used as default arguments inside of methods that need them. In general it is good to only require arguments that are needed to generate refreshed tokens. If you will not get a &quot;refresh_token&quot; in your flow, then you should require nothing.</dd> 
<dt>&quot;optional_init&quot;</dt> 
<dd>The parameters that can be passed into &quot;LWP::Authen::OAuth2-&gt;new(...)&quot; to initialize the service provider object. The default optional parameters are &quot;redirect_uri&quot; and &quot;scope&quot; which, if passed, do not have to be passed into other method calls. <p>The &quot;state&quot; is not included as an explicit hint that you should not simply use a default value.</p> <p>Note that these lists are deduped, so there is no harm in parameters being both required and optional, or appearing multiple times.</p> </dd> 
<dt>&quot;{authorization,request,refresh}_required_params&quot;</dt> 
<dd>These three methods list parameters that <b>must</b> be included in the authorization url, the post to request tokens, and the post to refresh tokens respectively. If you explicitly provide these lists of required parameters, and a user fails to provide one (or more) of the parameters, the generated error message can tell the user which parameters are missing.</dd> 
<dt>&quot;{authorization,request,refresh}_optional_params&quot;</dt> 
<dd>These three methods list parameters that <b>can</b> be included in the authorization url, the post to request tokens, and the post to refresh tokens respectively. In strict mode, supplying any parameters not included in more or required params will be an error. Otherwise this has little effect.</dd> 
<dt>&quot;{authorization,request,refresh}_default_params&quot;</dt> 
<dd>These three methods returns a list of key/value pairs mapping parameters to <b>default</b> values in the authorization url, the post to request tokens, and the post to get refreshed tokens respectively. Supplying these can stop people from having to supply the parameters themselves. <p>An example where this could be useful is to support a flow that uses different types of requests than normal. For example with some client types and service providers, you might use a type of request with a &quot;grant_type&quot; of &quot;password&quot; or &quot;client_credentials&quot;.</p> </dd> 
<dt>&quot;post_to_token_endpoint&quot;</dt> 
<dd>When a post to a token endpoint is constructed, this actually sends the request. The specification allows service providers to require authentication beyond what the specification requires, which may require cookies, specific headers, etc. This method allows you to address that case.</dd> 
<dt>&quot;access_token_class&quot;</dt> 
<dd>Given a &quot;token_type&quot;, what class implements access tokens of that type? If your provider creates a new token type, or implements an existing token type in a quirky way that requires a nonstandard model to handle, this method can let you add support for that. <p>The specification says that all the &quot;token_type&quot; must be case insensitive, so all types are lower cased for you.</p> <p>If the return value does not look like a package name, it is assumed to be an error message. As long as you have spaces in your error messages and normal looking class names, this should DWIM.</p> <p>See LWP::Authen::OAuth2::AccessToken for a description of the interface that your access token class needs to meet. (You do not have to subclass that - just duck typing here.)</p> </dd> 
<dt>&quot;oauth2_class&quot;</dt> 
<dd>Override this to cause &quot;LWP::Authen::OAuth2-&gt;new(...)&quot; to return an object in a custom class. This would be appropriate if people using your service provider need methods exposed that are not in LWP::Authen::OAuth2. <p>Few service provider classes should find a reason to do this, but it can be done if you need.</p> </dd> 
<dt>&quot;collect_action_params&quot;</dt> 
<dd>This is the method that processes parameters for a given action. Should your service provider support a new kind of request, you can use this along with the &quot;*_{required,more,default}_params&quot; functions to support it. <p>The implementation of &quot;request_tokens&quot; in this module give an example of how to use it.</p> </dd>
</dl> <h2>CONTRIBUTING</h2>
<p>Patches contributing new service provider subclasses to this distributions are encouraged. Should you wish to do so, please submit a git pull request that does the following:</p>
<dl> 
<dt>Implement your provider</dt> 
<dd>The more completely implemented, the better.</dd> 
<dt>Name it properly</dt> 
<dd>The name should be of the form:  <pre>    LWP::Authen::OAuth2::ServiceProvider::$ServiceProvider
    </pre> </dd> 
<dt>List it</dt> 
<dd>It needs to be listed as a known service provider in this module.</dd> 
<dt>Test it</dt> 
<dd>It is impossible to usefully test a service provider module without client secrets. However you can have public tests that it compiles, and private tests that will, if someone supplies the necessary secrets, run fuller tests that all works. See the existing unit tests for examples.</dd> 
<dt>Include it</dt> 
<dd>Your files need to be included in the &quot;MANIFEST&quot; in the root directory.</dd> 
<dt>Document Client Registration</dt> 
<dd>A developer should be able to read your module and know how to register themselves as a client of the service provider.</dd> 
<dt>List Client Types</dt> 
<dd>Please list the client types that the service provider uses, with just enough detail that a developer can figure out which one to use. Listed types should, of course, either be implemented or be documented as not implemented.</dd> 
<dt>Document important quirks</dt> 
<dd>If the service provider requires or allows useful parameters, try to mention them in your documentation.</dd> 
<dt>Document limitations</dt> 
<dd>If there are known limitations in your implementation, please state them.</dd> 
<dt>Link to official documentation</dt> 
<dd>If the service provider provides official OAuth 2 documentation, please link to it. Ideally a developer will not need to refer to it, but should know how to find it.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Ben Tilly, &lt;btilly at gmail.com&gt;</li> <li>Thomas Klausner &lt;domm@plix.at&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2022 by Ben Tilly, Rent.com, Thomas Klausner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
