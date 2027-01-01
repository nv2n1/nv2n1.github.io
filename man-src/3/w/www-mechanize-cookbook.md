---
title: "WWW::Mechanize::Cookbook(3)"
name: "www-mechanize-cookbook"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize-cookbook/"
description: "WWW::Mechanize::Cookbook – Recipes for using WWW::Mechanize"
---

<p>WWW::Mechanize::Cookbook – Recipes for using WWW::Mechanize</p> <h2>VERSION</h2>
<p>version 2.22</p> <h2>INTRODUCTION</h2>
<p>First, please note that many of these are possible just using LWP::UserAgent. Since &quot;WWW::Mechanize&quot; is a subclass of LWP::UserAgent, whatever works on &quot;LWP::UserAgent&quot; should work on &quot;WWW::Mechanize&quot;. See the lwpcook man page included with LWP.</p> <h2>BASICS</h2> <h3>Launch the WWW::Mechanize browser</h3>
<pre>    use WWW::Mechanize;
    my $mech = WWW::Mechanize-&gt;new( autocheck =&gt; 1 );
</pre>
<p>The &quot;autocheck =&gt; 1&quot; tells Mechanize to die if any IO fails, so you don't have to manually check. It's easier that way. If you want to do your own error checking, leave it out.</p> <h3>Fetch a page</h3>
<pre>    $mech-&gt;get( &quot;http://search.cpan.org&quot; );
    print $mech-&gt;content;
</pre>
<p>&quot;$mech-&gt;content&quot; contains the raw HTML from the web page. It is not parsed or handled in any way, at least through the &quot;content&quot; method.</p> <h3>Fetch a page into a file</h3>
<p>Sometimes you want to dump your results directly into a file. For example, there's no reason to read a JPEG into memory if you're only going to write it out immediately. This can also help with memory issues on large files.</p>

<pre>    $mech-&gt;get( &quot;http://www.cpan.org/src/stable.tar.gz&quot;,
                &quot;:content_file&quot; =&gt; &quot;stable.tar.gz&quot; );
</pre> <h3>Fetch a password-protected page</h3>
<p>Generally, just call &quot;credentials&quot; before fetching the page.</p>

<pre>    $mech-&gt;credentials( 'admin' =&gt; 'password' );
    $mech-&gt;get( 'http://10.11.12.13/password.html' );
    print $mech-&gt;content();
</pre>
<p>If this object may contact more than one host, scope the credentials to a single host with the four-argument form; see &quot;$mech-&gt;credentials( $username, $password )&quot; in WWW::Mechanize.</p> <h2>LINKS</h2> <h3>Find all image links</h3>
<p>Find all links that point to a JPEG, GIF or PNG.</p>

<pre>    my @links = $mech-&gt;find_all_links(
        tag =&gt; &quot;a&quot;, url_regex =&gt; qr/\.(jpe?g|gif|png)$/i );
</pre> <h3>Find all download links</h3>
<p>Find all links that have the word &quot;download&quot; in them.</p>

<pre>    my @links = $mech-&gt;find_all_links(
        tag =&gt; &quot;a&quot;, text_regex =&gt; qr/\bdownload\b/i );
</pre> <h2>ADVANCED</h2> <h3>See what will be sent without actually sending anything</h3>
<pre>    $mech-&gt;add_handler(&quot;request_send&quot;, sub { shift-&gt;dump; exit; });
    $mech-&gt;get(&quot;http://www.example.com&quot;);
</pre> <h2>SEE ALSO</h2>
<p>WWW::Mechanize</p> <h2>AUTHOR</h2>
<p>Andy Lester &lt;andy at petdance.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Andy Lester.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
