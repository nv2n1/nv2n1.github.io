---
title: "HTTP::Exception(3)"
name: "http-exception"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-exception/"
description: "HTTP::Exception – throw HTTP-Errors as (Exception::Class-) Exceptions"
---

<p>HTTP::Exception – throw HTTP-Errors as (Exception::Class-) Exceptions</p> <h2>VERSION</h2>
<p>version 0.04007</p> <h2>SYNOPSIS</h2>
<p>HTTP::Exception lets you throw HTTP-Errors as Exceptions.</p><pre><code>    use HTTP::Exception;
    # throw a 404 Exception
    HTTP::Exception-&gt;throw(404);
    # later in your framework
    eval { ... };
    if (my $e = HTTP::Exception-&gt;caught) {
        # do some errorhandling stuff
        print $e-&gt;code;             # 404
        print $e-&gt;status_message;   # Not Found
    }</code></pre><p>You can also throw HTTP::Exception-subclasses like this.</p><pre><code>    # same 404 Exception
    eval { HTTP::Exception::404-&gt;throw(); };
    eval { HTTP::Exception::NOT_FOUND-&gt;throw(); };</code></pre><p>And catch them accordingly.</p><pre><code>    # same 404 Exception
    eval { HTTP::Exception::404-&gt;throw(); };
    if (my $e = HTTP::Exception::405-&gt;caught)       { do stuff } # won't catch
    if (my $e = HTTP::Exception::404-&gt;caught)       { do stuff } # will catch
    if (my $e = HTTP::Exception::NOT_FOUND-&gt;caught) { do stuff } # will catch
    if (my $e = HTTP::Exception::4XX-&gt;caught)       { do stuff } # will catch all 4XX Exceptions
    if (my $e = HTTP::Exception-&gt;caught)            { do stuff } # will catch every HTTP::Exception
    if (my $e = Exception::Class-&gt;caught)           { do stuff } # catch'em all</code></pre><p>You can create Exceptions and not throw them, because maybe you want to set some fields manually. See "FIELDS" in HTTP::Exception and "ACCESSORS" in HTTP::Exception for more info.</p><pre><code>    # is not thrown, ie doesn't die, only created
    my $e = HTTP::Exception-&gt;new(404);
    # usual stuff works
    $e-&gt;code;               # 404
    $e-&gt;status_message      # Not Found
    # set status_message to something else
    $e-&gt;status_message('Nothing Here')
    # fails, because code is only an accessor, see section ACCESSORS below
    # $e-&gt;code(403);
    # and finally throw our prepared exception
    $e-&gt;throw;</code></pre><h2>DESCRIPTION</h2>
<p>Every HTTP::Exception is a Exception::Class - Class. So the same mechanisms apply as with Exception::Class-classes. In fact have a look at Exception::Class' docs for more general information on exceptions and Exception::Class::Base for information on what methods a caught exception also has.</p>
<p>HTTP::Exception is only a factory for HTTP::Exception::XXX (where X is a number) subclasses. That means that HTTP::Exception-&gt;new(404) returns a HTTP::Exception::404 object, which in turn is a HTTP::Exception::Base - Object.</p>
<p>Don't bother checking a caught HTTP::Exception::...-class with &quot;isa&quot; as it might not contain what you would expect. Use the code- or status_message-attributes and the is_ -methods instead.</p>
<p>The subclasses are created at compile-time, ie the first time you make &quot;use HTTP::Exception&quot;. See paragraph below for the naming scheme of those subclasses.</p>
<p>Subclassing the subclasses works as expected.</p> <h2>NAMING SCHEME</h2> <h3>HTTP::Exception::XXX</h3>
<p>X is a Number and XXX is a valid HTTP-Statuscode. All HTTP-Statuscodes are supported. See chapter &quot;COMPLETENESS&quot; in HTTP::Exception</p> <h3>HTTP::Exception::STATUS_MESSAGE</h3>
<p>STATUS_MESSAGE is the same name as a HTTP::Status Constant <b>WITHOUT</b> the HTTP_ at the beginning. So see &quot;CONSTANTS&quot; in HTTP::Status for more details.</p> <h2>IMPORTING SPECIFIC ERROR RANGES</h2>
<p>It is possible to load only specific ranges of errors. For example</p>

<pre>    use HTTP::Exception qw(5XX);
    HTTP::Exception::500-&gt;throw; # works
    HTTP::Exception::400-&gt;throw; # won't work anymore
</pre>
<p>will only create HTTP::Exception::500 till HTTP::Exception::510. In theory this should save some memory, but I don't have any numbers, that back up this claim.</p>
<p>You can load multiple ranges</p>

<pre>    use HTTP::Exception qw(3XX 4XX 5XX);
</pre>
<p>And there are aliases for ranges</p>

<pre>    use HTTP::Exception qw(CLIENT_ERROR)
</pre>
<p>The following aliases exist and load the specified ranges:</p>

<pre>    REDIRECTION   =&gt; 3XX
    CLIENT_ERROR  =&gt; 4XX
    SERVER_ERROR  =&gt; 5XX
    ERROR         =&gt; 4XX 5XX
    ALL           =&gt; 1XX 2XX 3XX 4XX 5XX
</pre>
<p>And of course, you can load multiple aliased ranges</p>

<pre>    use HTTP::Exception qw(REDIRECTION ERROR)
</pre>
<p>ALL is the same as not specifying any specific range.</p>

<pre>    # the same
    use HTTP::Exception qw(ALL);
    use HTTP::Exception;
</pre> <h2>ACCESSORS (READONLY)</h2> <h3>code</h3>
<p>A valid HTTP-Statuscode. See HTTP::Status for information on what codes exist.</p> <h3>is_info</h3>
<p>Return TRUE if &quot;$self-&quot;code&gt; is an <i>Informational</i> status code (1xx). This class of status code indicates a provisional response which can't have any content.</p> <h3>is_success</h3>
<p>Return TRUE if &quot;$self-&quot;code&gt; is a <i>Successful</i> status code (2xx).</p> <h3>is_redirect</h3>
<p>Return TRUE if &quot;$self-&quot;code&gt; is a <i>Redirection</i> status code (3xx). This class if status code indicates that further action needs to be taken by the user agent in order to fulfill the request.</p> <h3>is_error</h3>
<p>Return TRUE if &quot;$self-&quot;code&gt; is an <i>Error</i> status code (4xx or 5xx). The function return TRUE for both client error or a server error status codes.</p> <h3>is_client_error</h3>
<p>Return TRUE if &quot;$self-&quot;code&gt; is an <i>Client Error</i> status code (4xx). This class of status code is intended for cases in which the client seems to have erred.</p> <h3>is_server_error</h3>
<p>Return TRUE if &quot;$self-&quot;code&gt; is an <i>Server Error</i> status code (5xx). This class of status codes is intended for cases in which the server is aware that it has erred or is incapable of performing the request.</p>
<p><i>POD for is_ methods is Copy/Pasted from HTTP::Status, so check back there and</i> <i>alert me of changes.</i></p> <h2>FIELDS</h2>
<p>Fields are the same as ACCESSORS except they can be set. Either you set them during Exception creation (-&gt;new) or Exception throwing (-&gt;throw).</p>

<pre>    HTTP::Exception-&gt;new(200, status_message =&gt; &quot;Everything's fine&quot;);
    HTTP::Exception::200-&gt;new(status_message =&gt; &quot;Everything's fine&quot;);
    HTTP::Exception::OK-&gt;new(status_message =&gt; &quot;Everything's fine&quot;);
    HTTP::Exception-&gt;throw(200, status_message =&gt; &quot;Everything's fine&quot;);
    HTTP::Exception::200-&gt;throw(status_message =&gt; &quot;Everything's fine&quot;);
    HTTP::Exception::OK-&gt;throw(status_message =&gt; &quot;Everything's fine&quot;);
</pre>
<p>Catch them in your Webframework like this</p>

<pre>    eval { ... }
    if (my $e = HTTP::Exception-&gt;caught) {
        print $e-&gt;code;          # 200
        print $e-&gt;status_message # &quot;Everything's fine&quot; instead of the usual ok
    }
</pre> <h3>status_message</h3>
<p><b>DEFAULT</b> The HTTP-Statusmessage as provided by HTTP::Status</p>
<p>A Message, that represents the Execptions' Status for Humans.</p> <h2>PLACK</h2>
<p>HTTP::Exception can be used with Plack::Middleware::HTTPExceptions. But HTTP::Exception does not depend on Plack, you can use it anywhere else. It just plays nicely with Plack.</p> <h2>COMPLETENESS</h2>
<p>For the sake of completeness, HTTP::Exception provides exceptions for non-error-http-statuscodes. This means you can do</p>

<pre>    HTTP::Exception-&gt;throw(200);
</pre>
<p>which throws an Exception of type OK. Maybe useless, but complete. A more realworld-example would be a redirection</p>

<pre>    # all are exactly the same
    HTTP::Exception-&gt;throw(301, location =&gt; 'google.com');
    HTTP::Exception::301-&gt;throw(location =&gt; 'google.com');
    HTTP::Exception::MOVED_PERMANENTLY-&gt;throw(location =&gt; 'google.com');
</pre> <h2>CAVEATS</h2>
<p>The HTTP::Exception-Subclass-Creation relies on HTTP::Status. It's possible that the Subclasses change, when HTTP::Status' constants are changed.</p>
<p>New Subclasses are created automatically, when constants are added to HTTP::Status. That means in turn, that Subclasses disappear, when constants are removed from HTTP::Status.</p>
<p>Some constants were added to HTTP::Status' in February 2012. As a result HTTP::Exception broke. But that was the result of uncareful coding on my side. I think, that breaking changes are now quite unlikely.</p> <h2>AUTHOR</h2>
<p>Thomas Mueller, &quot;&lt;tmueller at cpan.org&gt;&quot;</p> <h2>SEE ALSO</h2> <h3>Exception::Class, Exception::Class::Base</h3>
<p>Consult Exception::Class' documentation for the Exception-Mechanism and Exception::Class::Base' docs for a list of methods our caught Exception is also capable of.</p> <h3>HTTP::Status</h3>
<p>Constants, Statuscodes and Statusmessages</p> <h3>HTTP::Throwable, built on top of the more modern Throwable framework (the successor to Exception::Class)</h3> <h3>Plack, especially Plack::Middleware::HTTPExceptions</h3>
<p>Have a look at Plack, because it rules in general. In the first place, this Module was written as the companion for Plack::Middleware::HTTPExceptions, but since it doesn't depend on Plack, you can use it anywhere else, too.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-http-exception at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=HTTP-Exception&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc HTTP::Exception
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=HTTP-Exception&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/HTTP-Exception&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/HTTP-Exception&gt;</p> </li> <li>Search CPAN <p>&lt;https://metacpan.org/release/HTTP-Exception&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2010 Thomas Mueller.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
