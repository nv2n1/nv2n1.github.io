---
title: "lwpcook(3)"
name: "lwpcook"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwpcook/"
description: "lwpcook – The libwww-perl cookbook"
---

<p>lwpcook – The libwww-perl cookbook</p> <h2>DESCRIPTION</h2>
<p>This document contain some examples that show typical usage of the libwww-perl library. You should consult the documentation for the individual modules for more detail.</p>
<p>All examples should be runnable programs. You can, in most cases, test the code sections by piping the program text directly to perl.</p> <h2>GET</h2>
<p>It is very easy to use this library to just fetch documents from the net. The LWP::Simple module provides the <b>get()</b> function that return the document specified by its URL argument:</p>

<pre>  use LWP::Simple;
  $doc = get 'http://search.cpan.org/dist/libwww-perl/';
</pre>
<p>or, as a perl one-liner using the <b>getprint()</b> function:</p>

<pre>  perl -MLWP::Simple -e 'getprint &quot;http://search.cpan.org/dist/libwww-perl/&quot;'
</pre>
<p>or, how about fetching the latest perl by running this command:</p>

<pre>  perl -MLWP::Simple -e '
    getstore &quot;ftp://ftp.sunet.se/pub/lang/perl/CPAN/src/latest.tar.gz&quot;,
             &quot;perl.tar.gz&quot;'
</pre>
<p>You will probably first want to find a CPAN site closer to you by running something like the following command:</p>

<pre>  perl -MLWP::Simple -e 'getprint &quot;http://www.cpan.org/SITES.html&quot;'
</pre>
<p>Enough of this simple stuff! The LWP object oriented interface gives you more control over the request sent to the server. Using this interface you have full control over headers sent and how you want to handle the response returned.</p>

<pre>  use LWP::UserAgent;
  $ua = LWP::UserAgent-&gt;new;
  $ua-&gt;agent(&quot;$0/0.1 &quot; . $ua-&gt;agent);
  # $ua-&gt;agent(&quot;Mozilla/8.0&quot;) # pretend we are very capable browser
  $req = HTTP::Request-&gt;new(
     GET =&gt; 'http://search.cpan.org/dist/libwww-perl/');
  $req-&gt;header('Accept' =&gt; 'text/html');
  # send request
  $res = $ua-&gt;request($req);
  # check the outcome
  if ($res-&gt;is_success) {
     print $res-&gt;decoded_content;
  }
  else {
     print &quot;Error: &quot; . $res-&gt;status_line . &quot;\n&quot;;
  }
</pre>
<p>The lwp-request program (alias GET) that is distributed with the library can also be used to fetch documents from WWW servers.</p> <h2>HEAD</h2>
<p>If you just want to check if a document is present (i.e. the URL is valid) try to run code that looks like this:</p>

<pre>  use LWP::Simple;
  if (head($url)) {
     # ok document exists
  }
</pre>
<p>The <b>head()</b> function really returns a list of meta-information about the document. The first three values of the list returned are the document type, the size of the document, and the age of the document.</p>
<p>More control over the request or access to all header values returned require that you use the object oriented interface described for GET above. Just s/GET/HEAD/g.</p> <h2>POST</h2>
<p>There is no simple procedural interface for posting data to a WWW server. You must use the object oriented interface for this. The most common POST operation is to access a WWW form application:</p>

<pre>  use LWP::UserAgent;
  $ua = LWP::UserAgent-&gt;new;
  my $req = HTTP::Request-&gt;new(
      POST =&gt; 'https://rt.cpan.org/Public/Dist/Display.html');
  $req-&gt;content_type('application/x-www-form-urlencoded');
  $req-&gt;content('Status=Active&amp;Name=libwww-perl');
  my $res = $ua-&gt;request($req);
  print $res-&gt;as_string;
</pre>
<p>Lazy people use the HTTP::Request::Common module to set up a suitable POST request message (it handles all the escaping issues) and has a suitable default for the content_type:</p>

<pre>  use HTTP::Request::Common qw(POST);
  use LWP::UserAgent;
  $ua = LWP::UserAgent-&gt;new;
  my $req = POST 'https://rt.cpan.org/Public/Dist/Display.html',
                [ Status =&gt; 'Active', Name =&gt; 'libwww-perl' ];
  print $ua-&gt;request($req)-&gt;as_string;
</pre>
<p>The lwp-request program (alias POST) that is distributed with the library can also be used for posting data.</p> <h2>PROXIES</h2>
<p>Some sites use proxies to go through fire wall machines, or just as cache in order to improve performance. Proxies can also be used for accessing resources through protocols not supported directly (or supported badly :-) by the libwww-perl library.</p>
<p>You should initialize your proxy setting before you start sending requests:</p>

<pre>  use LWP::UserAgent;
  $ua = LWP::UserAgent-&gt;new;
  $ua-&gt;env_proxy; # initialize from environment variables
  # or
  $ua-&gt;proxy(ftp  =&gt; 'http://proxy.myorg.com');
  $ua-&gt;proxy(wais =&gt; 'http://proxy.myorg.com');
  $ua-&gt;no_proxy(qw(no se fi));
  my $req = HTTP::Request-&gt;new(GET =&gt; 'wais://xxx.com/');
  print $ua-&gt;request($req)-&gt;as_string;
</pre>
<p>The LWP::Simple interface will call <b>env_proxy()</b> for you automatically. Applications that use the $ua-&gt;<b>env_proxy()</b> method will normally not use the $ua-&gt;<b>proxy()</b> and $ua-&gt;<b>no_proxy()</b> methods.</p>
<p>Some proxies also require that you send it a username/password in order to let requests through. You should be able to add the required header, with something like this:</p>

<pre> use LWP::UserAgent;
 $ua = LWP::UserAgent-&gt;new;
 $ua-&gt;proxy(['http', 'ftp'] =&gt; 'http://username:password@proxy.myorg.com');
 $req = HTTP::Request-&gt;new('GET',&quot;http://www.perl.com&quot;);
 $res = $ua-&gt;request($req);
 print $res-&gt;decoded_content if $res-&gt;is_success;
</pre>
<p>Replace &quot;proxy.myorg.com&quot;, &quot;username&quot; and &quot;password&quot; with something suitable for your site.</p> <h2>ACCESS TO PROTECTED DOCUMENTS</h2>
<p>Documents protected by basic authorization can easily be accessed like this:</p>

<pre>  use LWP::UserAgent;
  $ua = LWP::UserAgent-&gt;new;
  $req = HTTP::Request-&gt;new(GET =&gt; 'http://www.linpro.no/secret/');
  $req-&gt;authorization_basic('aas', 'mypassword');
  print $ua-&gt;request($req)-&gt;as_string;
</pre>
<p>The other alternative is to provide a subclass of <i>LWP::UserAgent</i> that overrides the <b>get_basic_credentials()</b> method. Study the <i>lwp-request</i> program for an example of this.</p> <h2>COOKIES</h2>
<p>Some sites like to play games with cookies. By default LWP ignores cookies provided by the servers it visits. LWP will collect cookies and respond to cookie requests if you set up a cookie jar. LWP doesn't provide a cookie jar itself, but if you install HTTP::CookieJar::LWP, it can be used like this:</p>

<pre>  use LWP::UserAgent;
  use HTTP::CookieJar::LWP;
  $ua = LWP::UserAgent-&gt;new(
      cookie_jar =&gt; HTTP::CookieJar::LWP-&gt;new,
  );
  # and then send requests just as you used to do
  $res = $ua-&gt;request(HTTP::Request-&gt;new(GET =&gt; &quot;http://no.yahoo.com/&quot;));
  print $res-&gt;status_line, &quot;\n&quot;;
</pre> <h2>HTTPS</h2>
<p>URLs with https scheme are accessed in exactly the same way as with http scheme, provided that an SSL interface module for LWP has been properly installed (see the <i>README.SSL</i> file found in the libwww-perl distribution for more details). If no SSL interface is installed for LWP to use, then you will get &quot;501 Protocol scheme 'https' is not supported&quot; errors when accessing such URLs.</p>
<p>Here's an example of fetching and printing a WWW page using SSL:</p>

<pre>  use LWP::UserAgent;
  my $ua = LWP::UserAgent-&gt;new;
  my $req = HTTP::Request-&gt;new(GET =&gt; 'https://www.helsinki.fi/');
  my $res = $ua-&gt;request($req);
  if ($res-&gt;is_success) {
      print $res-&gt;as_string;
  }
  else {
      print &quot;Failed: &quot;, $res-&gt;status_line, &quot;\n&quot;;
  }
</pre> <h2>MIRRORING</h2>
<p>If you want to mirror documents from a WWW server, then try to run code similar to this at regular intervals:</p>

<pre>  use LWP::Simple;
  %mirrors = (
     'http://www.sn.no/'                       =&gt; 'sn.html',
     'http://www.perl.com/'                    =&gt; 'perl.html',
     'http://search.cpan.org/distlibwww-perl/' =&gt; 'lwp.html',
     'gopher://gopher.sn.no/'                  =&gt; 'gopher.html',
  );
  while (($url, $localfile) = each(%mirrors)) {
     mirror($url, $localfile);
  }
</pre>
<p>Or, as a perl one-liner:</p>

<pre>  perl -MLWP::Simple -e 'mirror(&quot;http://www.perl.com/&quot;, &quot;perl.html&quot;)';
</pre>
<p>The document will not be transferred unless it has been updated.</p> <h2>LARGE DOCUMENTS</h2>
<p>If the document you want to fetch is too large to be kept in memory, then you have two alternatives. You can instruct the library to write the document content to a file (second $ua-&gt;<b>request()</b> argument is a file name):</p>

<pre>  use LWP::UserAgent;
  $ua = LWP::UserAgent-&gt;new;
  my $req = HTTP::Request-&gt;new(GET =&gt;
      'http://www.cpan.org/CPAN/authors/id/O/OA/OALDERS/libwww-perl-6.26.tar.gz');
  $res = $ua-&gt;request($req, &quot;libwww-perl.tar.gz&quot;);
  if ($res-&gt;is_success) {
     print &quot;ok\n&quot;;
  }
  else {
     print $res-&gt;status_line, &quot;\n&quot;;
  }
</pre>
<p>Or you can process the document as it arrives (second $ua-&gt;<b>request()</b> argument is a code reference):</p>

<pre>  use LWP::UserAgent;
  $ua = LWP::UserAgent-&gt;new;
  $URL = 'ftp://ftp.isc.org/pub/rfc/rfc-index.txt';
  my $expected_length;
  my $bytes_received = 0;
  my $res =
     $ua-&gt;request(HTTP::Request-&gt;new(GET =&gt; $URL),
               sub {
                   my($chunk, $res) = @_;
                   $bytes_received += length($chunk);
                   unless (defined $expected_length) {
                      $expected_length = $res-&gt;content_length || 0;
                   }
                   if ($expected_length) {
                        printf STDERR &quot;%d%% - &quot;,
                                  100 * $bytes_received / $expected_length;
                   }
                   print STDERR &quot;$bytes_received bytes received\n&quot;;
                   # XXX Should really do something with the chunk itself
                   # print $chunk;
               });
   print $res-&gt;status_line, &quot;\n&quot;;
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 1996-2001, Gisle Aas</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
