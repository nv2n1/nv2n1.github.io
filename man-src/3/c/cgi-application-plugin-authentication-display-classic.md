---
title: "CGI::Application::Plugin::Authentication::Display::Classic(3)"
name: "cgi-application-plugin-authentication-display-classic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-display-classic/"
description: "CGI::Application::Plugin::Authentication::Display::Classic – login box that works out of the box"
---

<p>CGI::Application::Plugin::Authentication::Display::Classic – login box that works out of the box</p> <h2>DESCRIPTION</h2>
<p>This module provides a login box that works out of the box but which can be configured to modify the styling.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor must be passed the CGI::Application object as the first non-object argument.</p> <h3>login_box</h3>
<p>This method will return the HTML for a login box that can be embedded into another page. This is the same login box that is used in the default authen_login runmode that the plugin provides.</p>
<p>You can set this option to customize the login form that is created when a user needs to be authenticated. If you wish to replace the entire login form with a completely custom version, then just set LOGIN_RUNMODE to point to your custom runmode.</p>
<p>All of the parameters listed below are optional, and a reasonable default will be used if left blank:</p>
<dl> 
<dt>TITLE (default: Sign In)</dt> 
<dd>the heading at the top of the login box</dd> 
<dt>USERNAME_LABEL (default: User Name)</dt> 
<dd>the label for the user name input</dd> 
<dt>PASSWORD_LABEL (default: Password)</dt> 
<dd>the label for the password input</dd> 
<dt>SUBMIT_LABEL (default: Sign In)</dt> 
<dd>the label for the submit button</dd> 
<dt>COMMENT (default: Please enter your username and password in the fields below.)</dt> 
<dd>a message provided on the first login attempt</dd> 
<dt>REMEMBERUSER_OPTION (default: 1)</dt> 
<dd>provide a checkbox to offer to remember the users name in a cookie so that their user name will be pre-filled the next time they log in</dd> 
<dt>REMEMBERUSER_LABEL (default: Remember User Name)</dt> 
<dd>the label for the remember user name checkbox</dd> 
<dt>REMEMBERUSER_COOKIENAME (default: CAPAUTHTOKEN)</dt> 
<dd>the name of the cookie where the user name will be saved</dd> 
<dt>REGISTER_URL (default: &lt;none&gt;)</dt> 
<dd>the URL for the register new account link</dd> 
<dt>REGISTER_LABEL (default: Register Now!)</dt> 
<dd>the label for the register new account link</dd> 
<dt>FORGOTPASSWORD_URL (default: &lt;none&gt;)</dt> 
<dd>the URL for the forgot password link</dd> 
<dt>FORGOTPASSWORD_LABEL (default: Forgot Password?)</dt> 
<dd>the label for the forgot password link</dd> 
<dt>INVALIDPASSWORD_MESSAGE (default: Invalid username or password&lt;br /&gt;(login attempt %d)</dt> 
<dd>a message given when a login failed</dd> 
<dt>INCLUDE_STYLESHEET (default: 1)</dt> 
<dd>use this to disable the built in style-sheet for the login box so you can provide your own custom styles</dd> 
<dt>FORM_SUBMIT_METHOD (default: post)</dt> 
<dd>use this to get the form to submit using 'get' instead of 'post'</dd> 
<dt>FOCUS_FORM_ONLOAD (default: 1)</dt> 
<dd>use this to automatically focus the login form when the page loads so a user can start typing right away.</dd> 
<dt>BASE_COLOUR (default: #445588)</dt> 
<dd>This is the base colour that will be used in the included login box. All other colours are automatically calculated based on this colour (unless you hardcode the colour values). In order to calculate other colours, you will need the Color::Calc module. If you do not have the Color::Calc module, then you will need to use fixed values for all of the colour options. All colour values besides the BASE_COLOUR can be simple percentage values (including the % sign). For example if you set the LIGHTER_COLOUR option to 80%, then the calculated colour will be 80% lighter than the BASE_COLOUR.</dd> 
<dt>LIGHT_COLOUR (default: 50% or #a2aac4)</dt> 
<dd>A colour that is lighter than the base colour.</dd> 
<dt>LIGHTER_COLOUR (default: 75% or #d0d5e1)</dt> 
<dd>A colour that is another step lighter than the light colour.</dd> 
<dt>DARK_COLOUR (default: 30% or #303c5f)</dt> 
<dd>A colour that is darker than the base colour.</dd> 
<dt>DARKER_COLOUR (default: 60% or #1b2236)</dt> 
<dd>A colour that is another step darker than the dark colour.</dd> 
<dt>GREY_COLOUR (default: #565656)</dt> 
<dd>A grey colour that is calculated by desaturating the base colour.</dd>
</dl>

<pre>  LOGIN_FORM =&gt; {
    TITLE              =&gt; 'Login',
    SUBMIT_LABEL       =&gt; 'Login',
    REMEMBERUSER_LABEL =&gt; 1,
    BASE_COLOUR        =&gt; '#0099FF',
    LIGHTER_COLOUR     =&gt; '#AAFFFF',
    DARK_COLOUR        =&gt; '50%',
  }
</pre> <h2>BUGS</h2>
<p>This is alpha software and as such, the features and interface are subject to change. So please check the Changes file when upgrading.</p> <h2>SEE ALSO</h2>
<p>CGI::Application, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Author: Cees Hek &lt;ceeshek@gmail.com&gt;; Co-maintainer: Nicholas Bamber &lt;nicholas@periapt.co.uk&gt;.</p> <h2>CREDITS</h2>
<p>Thanks to SiteSuite (http://www.sitesuite.com.au) for funding the development of this plugin and for releasing it to the world.</p>
<p>Thanks to Christian Walde for suggesting changes to fix the incompatibility with CGI::Application::Plugin::ActionDispatch and for help with github.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved. Copyright (c) 2010, Nicholas Bamber. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
