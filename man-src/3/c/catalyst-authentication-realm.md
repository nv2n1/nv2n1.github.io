---
title: "Catalyst::Authentication::Realm(3)"
name: "catalyst-authentication-realm"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-authentication-realm/"
description: "Catalyst::Authentication::Realm – Base class for realm objects."
---

<p>Catalyst::Authentication::Realm – Base class for realm objects.</p>  <h2>CONFIGURATION</h2>
<dl> 
<dt>class</dt> 
<dd>By default this class is used by Catalyst::Plugin::Authentication for all realms. The class parameter allows you to choose a different class to use for this realm. Creating a new Realm class can allow for authentication methods that fall outside the normal credential/store methodology.</dd> 
<dt>auto_create_user</dt> 
<dd>Set this to true if you wish this realm to auto-create user accounts when the user doesn't exist (most useful for remote authentication schemes).</dd> 
<dt>auto_update_user</dt> 
<dd>Set this to true if you wish this realm to auto-update user accounts after authentication (most useful for remote authentication schemes).</dd> 
<dt>use_session</dt> 
<dd>Sets session usage for this particular realm - overriding the global use_sesion setting.</dd>
</dl> <h2>METHODS</h2> <h3>new( $realmname, $config, $app )</h3>
<p>Instantiantes this realm, plus the specified store and credential classes.</p> <h3>store( )</h3>
<p>Returns an instance of the store object for this realm.</p> <h3>credential( )</h3>
<p>Returns an instance of the credential object for this realm.</p> <h3>find_user( $authinfo, $c )</h3>
<p>Retrieves the user given the authentication information provided. This is most often called from the credential. The default realm class simply delegates this call the store object. If enabled, auto-creation and auto-updating of users is also handled here.</p> <h3>authenticate( $c, $authinfo)</h3>
<p>Performs the authentication process for the current realm. The default realm class simply delegates this to the credential and sets the authenticated user on success. Returns the authenticated user object;</p> <h2>USER PERSISTENCE</h2>
<p>The Realm class allows complete control over the persistance of users between requests. By default the realm attempts to use the Catalyst session system to accomplish this. By overriding the methods below in a custom Realm class, however, you can handle user persistance in any way you see fit.</p> <h3>persist_user($c, $user)</h3>
<p>persist_user is the entry point for saving user information between requests in most cases this will utilize the session. By default this uses the catalyst session system to store the user by calling for_session on the active store. The user object must be a subclass of Catalyst::Authentication::User. If you have updated the user object, you must call persist_user again to ensure that the persisted user object reflects your updates.</p> <h3>remove_persisted_user($c)</h3>
<p>Removes any persisted user data. By default, removes the user from the session.</p> <h3>user_is_restorable( $c )</h3>
<p>Returns whether there is a persisted user that may be restored. Returns a token used to restore the user. With the default session persistance it returns the raw frozen user information.</p> <h3>restore_user($c, [$frozen_user])</h3>
<p>Restores the user from the given frozen_user parameter, or if not provided, using the response from $self-&gt;<b>user_is_restorable()</b>; Uses $self-&gt;<b>from_session()</b> to decode the frozen user.</p> <h3>failed_user_restore($c)</h3>
<p>If there is a session to restore, but the restore fails for any reason then this method is called. This method supplied just removes the persisted user, but can be overridden if required to have more complex logic (e.g. finding a the user by their 'old' username).</p> <h3>from_session($c, $frozenuser )</h3>
<p>Decodes the frozenuser information provided and returns an instantiated user object. By default, this call is delegated to $store-&gt;<b>from_session()</b>.</p> <h3>save_user_in_session($c, $user)</h3>
<p>DEPRECATED. Use persist_user instead. (this simply calls persist_user)</p>
