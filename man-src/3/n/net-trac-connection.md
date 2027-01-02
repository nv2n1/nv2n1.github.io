---
title: "Net::Trac::Connection(3)"
name: "net-trac-connection"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-trac-connection/"
description: "Net::Trac::Connection – Connection to a remote Trac server"
---

<p>Net::Trac::Connection – Connection to a remote Trac server</p> <h2>DESCRIPTION</h2>
<p>This class represents a connection to a remote Trac instance. It is required by all other classes which need to talk to Trac.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Trac::Connection;
    my $trac = Net::Trac::Connection-&gt;new( 
        url      =&gt; 'http://trac.example.com',
        user     =&gt; 'snoopy',
        password =&gt; 'doghouse'
    );</code></pre><h2>ACCESSORS</h2> <h3>url</h3>
<p>The url of the Trac instance used by this connection. Read-only after initialization.</p> <h3>user</h3> <h3>password</h3> <h2>ACCESSORS / MUTATORS</h2> <h3>logged_in [BOOLEAN]</h3>
<p>Gets/sets a boolean indicating whether or not the connection is logged in yet.</p> <h3>mech [MECH]</h3>
<p>Gets/sets the Net::Trac::Mechanize (or subclassed) object for this connection to use. Unless you want to replace it with one of your own, the default will suffice.</p> <h2>METHODS</h2> <h3>new PARAMHASH</h3>
<p>Creates a new Net::Trac::Connection given a paramhash with values for the keys &quot;url&quot;, &quot;user&quot;, and &quot;password&quot;.</p> <h3>ensure_logged_in</h3>
<p>Ensures this connection is logged in. Returns true on success, and undef on failure. Sets the &quot;logged_in&quot; flag.</p> <h2>PRIVATE METHODS</h2> <h3>_fetch URL</h3>
<p>Fetches the provided <b>relative</b> URL from the Trac server. Returns undef on an error (after &quot;warn&quot;ing) and the content (&quot;$self-&quot;mech-&gt;content&gt;) on success.</p> <h3>_warn_on_error URL</h3>
<p>Checks the last request for an error condition and warns about them if found. Returns with a <b>TRUE</b> value if errors occurred and a <b>FALSE</b> value otherwise for nicer conditionals.</p> <h3>_tsv_to_struct PARAMHASH</h3>
<p>Takes a paramhash of the keys &quot;data&quot; Given TSV data this method will return a reference to an array.</p> <h2>LICENSE</h2>
<p>Copyright 2008-2009 Best Practical Solutions.</p>
<p>This package is licensed under the same terms as Perl 5.8.8.</p>
