---
title: "OAuth::Lite2::Server::DataHandler(3)"
name: "oauth-lite2-server-datahandler"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-server-datahandler/"
description: "OAuth::Lite2::Server::DataHandler – Base class that specifies interface for data handler for your service."
---

<p>OAuth::Lite2::Server::DataHandler – Base class that specifies interface for data handler for your service.</p> <h2>DESCRIPTION</h2>
<p>This connects OAuth::Lite2 library to your service.</p>
<p>This specifies an interface to handle data stored in your application. You must inherit this and implement the subroutines according to the interface contract.</p> <h2>SYNOPSIS</h2>
<pre><code>    package YourDataHandler;
    
    use strict;
    use warnings;
    use parent 'OAuth::Lite2::Server::DataHandler';</code></pre><h2>METHODS</h2> <h3>init</h3>
<p>This method can be implemented to initialize your subclass.</p> <h2>INTERFACES</h2> <h3>request</h3>
<p>Returns &lt;Plack::Request&gt; object.</p> <h3>validate_client( $client_id, $client_secret, $grant_type )</h3>
<p>This method is used by Token Endpoint. This method will be called all the time, regardless of the grant_type setting.</p>
<p>This is the place to check if the client_id and client credentials are valid, as well as checking if the client is allowed to use this grant_type.</p>
<p>If all the checks are successful, return 1. Otherwise return 0.</p> <h3>get_user_id( $username, $password )</h3>
<p>This method is used by Token Endpoint, when requested grant_type is 'password'.</p>
<p>The username and password are provided. You should check if the credentials are valid or not.</p>
<p>If the checks are successful, return the user's identifier. The user's identifier is managed by your service.</p> <h3>create_or_update_auth_info( %params )</h3>
<p>Create and save new authorization info. Should return OAuth::Lite2::Model::AuthInfo object.</p> <h3>create_or_update_access_token( %params )</h3>
<p>Create and save new access token. Should return OAuth::Lite2::Model::AccessToken object.</p> <h3>get_auth_info_by_code( $code )</h3>
<p>This method is used when the client obtains an access_token using an authorization-code that was issued by server with user's authorization.</p>
<p>The Web Server Profile requires this interface.</p>
<p>Should return OAuth::Lite2::Model::AuthInfo object.</p> <h3>get_auth_info_by_refresh_token( $refresh_token )</h3>
<p>This method is used when the access_token is refreshed.</p>
<p>Should return OAuth::Lite2::Model::AuthInfo object.</p> <h3>get_access_token( $token )</h3>
<p>This interface is used on a protected resource endpoint. See Plack::Middleware::Auth::OAuth2::ProtectedResource.</p>
<p>Returns an access token which allows access to the protected attributes. Should return OAuth::Lite2::Model::AccessToken object.</p> <h3>get_auth_info_by_id( $auth_id )</h3>
<p>This method is used on a protected resource endpoint. See Plack::Middleware::Auth::OAuth2::ProtectedResource.</p>
<p>This method is called after the get_access_token method. Returns authorization-info that is related to the $auth_id and access-token.</p>
<p>Should return OAuth::Lite2::Model::AuthInfo object.</p> <h3>validate_client_by_id( $client_id )</h3>
<p>This hook is called on protected resource endpoint. See Plack::Middleware::Auth::OAuth2::ProtectedResource.</p>
<p>After checking if the token is valid, you can check if the client related the token is valid in this method.</p>
<p>If the validation of the client_id is successful, return 1. Otherwise return 0.</p> <h3>validate_user_by_id( $user_id )</h3>
<p>This hook is called on protected resource endpoint. See Plack::Middleware::Auth::OAuth2::ProtectedResource.</p>
<p>After checking if token is valid, you can check if the user related the token is valid in this method.</p>
<p>If the validation of the user is successful, return 1. Otherwise return 0.</p> <h3>get_group_id_by_client_id ( $client_id )</h3>
<p>If client_id has group_id, return it.</p> <h3>validate_grouping_scope ( $client_id, $scope )</h3>
<p>If scope value is allowed, return 1.</p> <h3>create_server_state ( $client_id )</h3>
<p>Create and save OAuth::Lite2::Model::ServerState object.</p> <h3>get_user_id_by_external_assertion ( %params )</h3>
<p>This method is used by Token Endpoint, when requested grant_type is 'federation-bearer'.</p>
<p>The external service assertion is provided. You should check if the related external service account is valid or not. If the checks are successful, return the user's identifier. The user's identifier is managed by your service.</p> <h2>AUTHOR</h2>
<p>Ryo Ito, &lt;ritou.06@gmail.com&gt;</p>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
