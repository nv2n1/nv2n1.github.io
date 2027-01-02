---
title: "CGI::Session::ErrorHandler(3)"
name: "cgi-session-errorhandler"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-errorhandler/"
description: "CGI::Session::ErrorHandler – error handling routines for CGI::Session"
---

<p>CGI::Session::ErrorHandler – error handling routines for CGI::Session</p> <h2>SYNOPSIS</h2>
<pre><code>    require CGI::Session::ErrorHandler;
    @ISA = qw( CGI::Session::ErrorHandler );
    sub some_method {
        my $self = shift;
        unless (  $some_condition ) {
            return $self-&gt;set_error("some_method(): \$some_condition isn't met");
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Session::ErrorHandler provides <b>set_error()</b> and <b>errstr()</b> methods for setting and accessing error messages from within CGI::Session's components. This method should be used by driver developers for providing CGI::Session-standard error handling routines for their code</p> <h3>METHODS</h3>
<dl> 
<dt>set_error($message)</dt> 
<dd>Implicitly defines $pkg_name::errstr and sets its value to $message. Return value is <b>always</b> undef.</dd> 
<dt><b>errstr()</b></dt> 
<dd>Returns whatever value was set by the most recent call to <b>set_error()</b>. If no message as has been set yet, the empty string is returned so the message can still concatenate without a warning.</dd>
</dl> <h2>LICENSING</h2>
<p>For support and licensing information see CGI::Session.</p>
