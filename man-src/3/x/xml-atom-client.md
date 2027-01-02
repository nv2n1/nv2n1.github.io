---
title: "XML::Atom::Client(3)"
name: "xml-atom-client"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-atom-client/"
description: "XML::Atom::Client – A client for the Atom API"
---

<p>XML::Atom::Client – A client for the Atom API</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Atom::Client;
    use XML::Atom::Entry;
    my $api = XML::Atom::Client-&gt;new;
    $api-&gt;username('Melody');
    $api-&gt;password('Nelson');
    my $entry = XML::Atom::Entry-&gt;new;
    $entry-&gt;title('New Post');
    $entry-&gt;content('Content of my post.');
    my $EditURI = $api-&gt;createEntry($PostURI, $entry);
    my $feed = $api-&gt;getFeed($FeedURI);
    my @entries = $feed-&gt;entries;
    my $entry = $api-&gt;getEntry($EditURI);</code></pre><h2>DESCRIPTION</h2>
<p><i>XML::Atom::Client</i> implements a client for the Atom API described at <i>http://bitworking.org/projects/atom/draft-gregorio-09.html</i>, with the authentication scheme described at <i>http://www.intertwingly.net/wiki/pie/DifferentlyAbledClients</i>.</p>
<p><b>NOTE:</b> the API, and particularly the authentication scheme, are still in flux.</p> <h2>USAGE</h2> <h3>XML::Atom::Client-&gt;new(%param)</h3> <h3>$api-&gt;use_soap([ 0 | 1 ])</h3>
<p><i>XML::Atom::Client</i> supports both the REST and SOAP-wrapper versions of the Atom API. By default, the REST version of the API will be used, but you can turn on the SOAP wrapper--for example, if you need to connect to a server that supports only the SOAP wrapper--by calling <i>use_soap</i> with a value of 1:</p>

<pre>    $api-&gt;use_soap(1);
</pre>
<p>If called without arguments, returns the current value of the flag.</p> <h3>$api-&gt;username([ $username ])</h3>
<p>If called with an argument, sets the username for login to <i></i><i>$username</i><i></i>.</p>
<p>Returns the current username that will be used when logging in to the Atom server.</p> <h3>$api-&gt;password([ $password ])</h3>
<p>If called with an argument, sets the password for login to <i></i><i>$password</i><i></i>.</p>
<p>Returns the current password that will be used when logging in to the Atom server.</p> <h3>$api-&gt;createEntry($PostURI, $entry)</h3>
<p>Creates a new entry.</p>
<p><i></i><i>$entry</i><i></i> must be an <i>XML::Atom::Entry</i> object.</p> <h3>$api-&gt;getEntry($EditURI)</h3>
<p>Retrieves the entry with the given URL <i></i><i>$EditURI</i><i></i>.</p>
<p>Returns an <i>XML::Atom::Entry</i> object.</p> <h3>$api-&gt;updateEntry($EditURI, $entry)</h3>
<p>Updates the entry at URL <i></i><i>$EditURI</i><i></i> with the entry <i></i><i>$entry</i><i></i>, which must be an <i>XML::Atom::Entry</i> object.</p>
<p>Returns true on success, false otherwise.</p> <h3>$api-&gt;deleteEntry($EditURI)</h3>
<p>Deletes the entry at URL <i></i><i>$EditURI</i><i></i>.</p> <h3>$api-&gt;getFeed($FeedURI)</h3>
<p>Retrieves the feed at <i></i><i>$FeedURI</i><i></i>.</p>
<p>Returns an <i>XML::Atom::Feed</i> object representing the feed returned from the server.</p> <h3>ERROR HANDLING</h3>
<p>Methods return &quot;undef&quot; on error, and the error message can be retrieved using the <i>errstr</i> method.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Please see the <i>XML::Atom</i> manpage for author, copyright, and license information.</p>
