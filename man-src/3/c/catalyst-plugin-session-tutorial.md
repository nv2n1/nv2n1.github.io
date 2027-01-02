---
title: "Catalyst::Plugin::Session::Tutorial(3)"
name: "catalyst-plugin-session-tutorial"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-session-tutorial/"
description: "Catalyst::Plugin::Session::Tutorial – Understanding and using sessions."
---

<p>Catalyst::Plugin::Session::Tutorial – Understanding and using sessions.</p> <h2>ASSUMPTIONS</h2>
<p>This tutorial assumes that you are familiar with web applications in general and Catalyst specifically (up to models and configuration), and that you know what HTTP is.</p> <h2>WHAT ARE SESSIONS</h2>
<p>When users use a site, especially one that knows who they are (sites you log in to, sites which let you keep a shopping cart, etc.), the server preparing the content has to know that request X comes from client A while request Y comes from client B, so that each user gets the content meant for them.</p>
<p>The problem is that HTTP is a stateless protocol. This means that every request is distinct, and even if it comes from the same client, it's difficult to know that.</p>
<p>The way sessions are maintained between distinct requests is that the client says, for every request, &quot;I'm client A&quot; or &quot;I'm client B&quot;.</p>
<p>This piece of data that tells the server &quot;I'm X&quot; is called the session ID, and the threading of several requests together is called a session.</p> <h2>HOW SESSIONS WORK</h2> <h3>Cookies</h3>
<p>HTTP has a feature that lets this become easier, called cookies. A cookie is something the server asks the client to save somewhere, and resend every time a request is made.</p>
<p>The way they work is that the server sends the &quot;Set-Cookie&quot; header, with a cookie name, a value, and some metadata (like when it expires, what paths it applies to, etc.). The client saves this.</p>
<p>Then, on every subsequent request the client will send a &quot;Cookie&quot; header, with the cookie name and value.</p> <h3>Cookie Alternatives</h3>
<p>Another way is to make sure that the session ID is repeated is to include it in every URI.</p>
<p>This can be as either a part of the path, or as a query parameter.</p>
<p>This technique has several issues which are discussed in &quot;CAVEATS&quot; in Catalyst::Plugin::Session::State::URI.</p> <h3>Server-Side Behavior</h3>
<p>When the server receives the session ID it can then look this key up in a database of some sort. For example the database can contain a shopping cart's contents, user preferences, etc.</p> <h2>USING SESSIONS</h2>
<p>In Catalyst, the Catalyst::Plugin::Session plugin provides an API for convenient handling of session data. This API is based on the older, less flexible and less reliable Catalyst::Plugin::Session::FastMmap.</p>
<p>The plugin is modular, and requires backend plugins to be used.</p> <h3>State Plugins</h3>
<p>State plugins handle session ID persistence. For example Catalyst::Plugin::Session::State::Cookie creates a cookie with the session ID in it.</p>
<p>These plugins will automatically set &quot;$c-&gt;sessionid&quot; at the beginning of the request, and automatically cause &quot;$c-&gt;sessionid&quot; to be saved by the client at the end of the request.</p> <h3>Store Plugins</h3>
<p>The backend into which session data is stored is provided by these plugins. For example, Catalyst::Plugin::Session::Store::DBI uses a database table to store session data, while Catalyst::Plugin::Session::Store::FastMmap uses Cache::FastMmap.</p> <h3>Configuration</h3>
<p>First you need to load the appropriate plugins into your Catalyst application:</p>

<pre>    package MyApp;
    use Catalyst qw/
        Session
        Session::State::Cookie
        Session::Store::File
    /;
</pre>
<p>This loads the session API, as well as the required backends of your choice.</p>
<p>After the plugins are loaded they need to be configured. This is done according to &quot;Configure_your_application&quot; in Catalyst::Manual::Cookbook.</p>
<p>Each backend plugin requires its own configuration options (with most plugins providing sensible defaults). The session API itself also has configurable options listed in &quot;CONFIGURATION&quot; in Catalyst::Plugin::Session.</p>
<p>For the plugins above we don't need any configuration at all - they should work out of the box, but suppose we did want to change some things around, it'll look like this:</p>

<pre>    MyApp-&gt;config( 'Plugin::Session' =&gt; {
        cookie_name =&gt; &quot;my_fabulous_cookie&quot;,
        storage     =&gt; &quot;/path/to/store_data_file&quot;,
    });
</pre> <h3>Usage</h3>
<p>Now, let's say we have an online shop, and the user is adding an item to the shopping cart.</p>
<p>Typically the item the user was viewing would have a form or link that adds the item to the cart.</p>
<p>Suppose this link goes to &quot;/cart/add/foo_baz/2&quot;, meaning that we want two units of the item &quot;foo_baz&quot; to be added to the cart.</p>
<p>Our &quot;add&quot; action should look something like this:</p>

<pre>    package MyApp::Controller::Cart;
    sub add : Local {
        my ( $self, $c, $item_id, $quantity ) = @_;
        $quantity ||= 1;
        if ( $c-&gt;model(&quot;Items&quot;)-&gt;item_exists($item_id) ) {
            $c-&gt;session-&gt;{cart}{$item_id} += $quantity;
        } else {
            die &quot;No such item&quot;;
        }
    }
</pre>
<p>The way this works is that &quot;$c-&gt;session&quot; always returns a hash reference to some data which is stored by the storage backend plugin. The hash reference returned always contains the same items that were in there at the end of the last request.</p>
<p>All the mishmash described above is done automatically. First, the method looks to see if a session ID is set. This session ID will be set by the State plugin if appropriate, at the start of the request (e.g. by looking at the cookies sent by the client).</p>
<p>If a session ID is set, the store will be asked to retrieve the session data for that specific session ID, and this is returned from &quot;$c-&gt;session&quot;. This retrieval is cached, and will only happen once per request, if at all.</p>
<p>If a session ID is not set, a new one is generated, a new anonymous hash is created and saved in the store with the session ID as the key, and the reference to the hash is returned.</p>
<p>The action above takes this hash reference, and updates a nested hash within it, that counts quantity of each item as stored in the cart.</p>
<p>Any cart-listing code can then look into the session data and use it to display the correct items, which will, of course, be remembered across requests.</p>
<p>Here is an action some Template Toolkit example code that could be used to generate a cart listing:</p>

<pre>    sub list_cart : Local {
        my ( $self, $c ) = @_;
        # get the cart data, that maps from item_id to quantity
        my $cart = $c-&gt;session-&gt;{cart} || {};
        # this is our abstract model in which items are stored
        my $storage = $c-&gt;model(&quot;Items&quot;);
        # map from item_id to item (an object or hash reference)
        my %items = map { $_ =&gt; $storage-&gt;get_item($_) } keys %$cart;
        # put the relevant info on the stash
        $c-&gt;stash-&gt;{cart}{items} = \%items;
        $c-&gt;stash-&gt;{cart}{quantity} = $cart;
    }
</pre>
<p>And [a part of] the template it forwards to:</p>

<pre>    &lt;table&gt;
        &lt;thead&gt;
            &lt;tr&gt;
                &lt;th&gt;Item&lt;/th&gt;
                &lt;th&gt;Quantity&lt;/th&gt;
                &lt;th&gt;Price&lt;/th&gt;
                &lt;th&gt;remove&lt;/th&gt;
            &lt;/tr&gt;
        &lt;/thead&gt;
        &lt;tbody&gt;
        [%# the table body lists all the items in the cart %]
        [% FOREACH item_id = cart.items.keys %]
            [%# each item has its own row in the table %]
            [% item = cart.items.$item_id %]
            [% quantity = cart.quantity.$item_id %]
            &lt;tr&gt;
                &lt;td&gt;
                    [%# item.name is an attribute in the item
                      # object, as loaded from the store %]
                    [% item.name %]
                &lt;/td&gt;
                &lt;td&gt;
                    [%# supposedly this is part of a form where you
                      # can update the quantity %]
                    &lt;input type=&quot;text&quot; name=&quot;[% item_id %]_quantity&quot;
                        value=&quot;[% quantity %]&quot; /&gt;
                &lt;/td&gt;
                &lt;td&gt; $ [% item.price * quantity %] &lt;/td&gt;
                &lt;td&gt;
                    &lt;a href=&quot;[% c.uri_for('/cart/remove') %]/[% item_id %]&quot;&gt;
                        &lt;img src=&quot;/static/trash_can.png&quot; /&gt;
                    &lt;/a&gt;
                &lt;/td&gt;
        [% END %]
        &lt;tbody&gt;
        &lt;tfoot&gt;
            &lt;tr&gt;
                &lt;td colspan=&quot;2&quot;&gt; Total: &lt;/td&gt;
                &lt;td&gt;
                    [%# calculate sum in this cell - too
                      # much headache for a tutorial ;-) %]
                &lt;/td&gt;
                &lt;td&gt;
                    &lt;a href=&quot;[% c.uri_for('/cart/empty') %]&quot;&gt;Empty cart&lt;/a&gt;
                &lt;/td&gt;
            &lt;/tr&gt;
        &lt;/tfoot&gt;
    &lt;/table&gt;
</pre>
<p>As you can see the way that items are added into &quot;$c-&gt;session-&gt;{cart}&quot; is pretty simple. Since &quot;$c-&gt;session&quot; is restored as necessary, and contains data from previous requests by the same client, the cart can be updated as the user navigates the site pretty transparently.</p> <h2>SECURITY ISSUES</h2>
<p>These issues all relate to how session data is managed, as described above. These are not issues you should be concerned about in your application code, but are here for their educational value.</p> <h3>(Not) Trusting the Client</h3>
<p>In order to avoid the overhead of server-side data storage, the session data can be included in the cookie itself.</p>
<p>There are two problems with this:</p>
<dl> 
<dt>1.</dt> 
<dd>The user can change the data.</dd> 
<dt>2.</dt> 
<dd>Cookies have a 4 kilobyte size limit. <p>The size limit is of no concern in this section, but data changing is. In the database scheme the data can be trusted, since the user can neither read nor write it. However, if the data is delegated to the user, then special measures have to be added for ensuring data integrity, and perhaps secrecy too.</p> <p>This can be implemented by encrypting and signing the cookie data, but this is a big headache.</p> </dd>
</dl> <h3>Session Hijacking</h3>
<p>What happens when client B says &quot;I'm client A&quot;? Well, basically, the server buys it. There's no real way around it.</p>
<p>The solution is to make &quot;I'm client A&quot; a difficult thing to say. This is why session IDs are randomized. If they are properly randomized, session IDs are so hard to guess that they must be stolen instead.</p>
<p>This is called session hijacking. There are several ways one might hijack another user's session.</p>
<p><i>Cross Site Scripting</i></p>
<p>One is by using cross site scripting attacks to steal the cookie data. In community sites, where users can cause the server to display arbitrary HTML, they can use this to put JavaScript code on the server.</p>
<p>If the server does not enforce a strict subset of tags that may be used, the malicious user could use this code to steal the cookies (there is a JavaScript API that lets cookies be accessed, but this code has to be run on the same website that the cookie came from).</p>
<p><i>Social Engineering</i></p>
<p>By tricking a user into revealing a URI with session data embedded in it (when cookies are not used), the session ID can also be stolen.</p>
<p>Also, a naive user could be tricked into showing the cookie data from the browser to a malicious user.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p>
