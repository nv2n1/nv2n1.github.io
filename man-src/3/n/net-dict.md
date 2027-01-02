---
title: "Net::Dict(3)"
name: "net-dict"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dict/"
description: "Net::Dict – client API for accessing dictionary servers (RFC 2229)"
---

<p>Net::Dict – client API for accessing dictionary servers (RFC 2229)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Dict;
    $dict = Net::Dict-&gt;new('dict.server.host');
    $h    = $dict-&gt;define("word");
    foreach $i (@{$h}) {
        ($db, $def) = @{$i};
        . . .
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::Dict&quot; is a perl class for looking up words and their definitions on network dictionary servers. &quot;Net::Dict&quot; provides a simple DICT client API for the network protocol described in RFC2229. Quoting from that RFC:</p>
<dl> 
<dt>•</dt> 
<dd>The Dictionary Server Protocol (DICT) is a TCP transaction based query/response protocol that allows a client to access dictionary definitions from a set of natural language dictionary databases.</dd>
</dl>
<p>An instance of Net::Dict represents a connection to a single DICT server. For example, to connect to the dictionary server at &quot;dict.org&quot;, you would write:</p>

<pre>    $dict = Net::Dict-&gt;new('dict.org');
</pre>
<p>A DICT server can provide any number of dictionaries, which are referred to as <i>databases</i>. Each database has a <i>name</i> and a <i>title</i>. The name is a short identifier, typically just one word, used to refer to that database. The title is a brief one-line description of the database. For example, at the time of writing, the &quot;dict.org&quot; server has 11 databases, including a version of Webster's dictionary from 1913. The name of the database is <i>web1913</i>, and the title is <i>Webster's Revised Unabridged Dictionary (1913)</i>.</p>
<p>To look up definitions for a word, you use the &quot;define&quot; method:</p>

<pre> $dref = $dict-&gt;define('banana');
</pre>
<p>This returns a reference to a list; each entry in the list is a reference to a two item list:</p>

<pre> [ $dbname, $definition ]
</pre>
<p>The first entry is a <i>database name</i> as introduced above. The second entry is the text of a definition from the specified dictionary.</p> <h3>MATCHING WORDS</h3>
<p>In addition the looking up word definitions, you can lookup a list of words which match a given pattern, using the <b></b><b>match()</b><b></b> method. Each DICT server typically supports a number of <i>strategies</i> which can be used to match words against a pattern. For example, using <b>prefix</b> strategy with a pattern &quot;anti&quot; would find all words in databases which start with &quot;anti&quot;:</p>

<pre> @mref = $dict-&gt;match('anti', 'prefix');
 foreach my $match (@{ $mref }) {
     ($db, $word) = @{ $match };
 }
</pre>
<p>Similarly the <b>suffix</b> strategy is used to search for words which end in a given pattern. The <b></b><b>strategies()</b><b></b> method is used to request a list of supported strategies - see &quot;METHODS&quot; for more details.</p> <h3>SELECTING DATABASES</h3>
<p>By default Net::Dict will look in all databases on the DICT server. This is specified with a special database name of &quot;*&quot;. You can specify the database(s) to search explicitly, as additional arguments to the <b>define</b> and <b>match</b> methods:</p>

<pre> $dref = $dict-&gt;define('banana', 'wn', 'web1913');
</pre>
<p>Rather than specify the databases to use every time, you can change the default from '*' using the &quot;setDicts&quot; method:</p>

<pre> $dict-&gt;setDicts('wn', 'web1913');
</pre>
<p>Any subsequent calls to <b>define</b> or <b>match</b> will refer to these databases, unless over-ridden with additional arguments to the method. You can find out what databases are available on a server using the &quot;dbs&quot; method:</p>

<pre> %dbhash = $dict-&gt;dbs();
</pre>
<p>Each entry in the returned hash has the name of a database as the key, and the corresponding title as the value.</p>
<p>There is another special database name - &quot;!&quot; - which says that all databases should be searched, but as soon as a definition is found, no further databases should be searched.</p> <h2>CONSTRUCTOR</h2>
<pre> $dict = Net::Dict-&gt;new (HOST [,OPTIONS]);
</pre>
<p>This is the constructor for a new Net::Dict object. &quot;HOST&quot; is the name of the remote host on which a Dict server is running. This is required, and must be an explicit host name.</p>
<p>The constructor makes a connection to the remote DICT server, and sends the CLIENT command, to identify the client to the server.</p>
<p><b>Note:</b> previous versions let you give an empty string for the hostname, resulting in selection of default hosts. This behaviour is no longer supported.</p>
<p>&quot;OPTIONS&quot; are passed in a hash like fashion, using key and value pairs. Possible options are:</p>
<dl> 
<dt><b>Port</b></dt> 
<dd>The port number to connect to on the remote machine for the Dict connection (a default port number is 2628, according to RFC2229).</dd> 
<dt><b>Client</b></dt> 
<dd>The string to send as the CLIENT identifier. If not set, then a default identifier for Net::Dict is sent.</dd> 
<dt><b>Timeout</b></dt> 
<dd>Sets the timeout for the connection, in seconds. Defaults to 120.</dd> 
<dt><b>Debug</b></dt> 
<dd>The debug level - a non-zero value will resulting in debugging information being generated, particularly when errors occur. Can be changed later using the &quot;debug&quot; method, which is inherited from Net::Cmd. More on the debug method can be found in Net::Cmd.</dd>
</dl>
<p>Making everything explicit, here's how you might call the constructor in your client:</p>

<pre> $dict = Net::Dict-&gt;new($HOST,
                        Port    =&gt; 2628,
                        Client  =&gt; &quot;myclient v$VERSION&quot;,
                        Timeout =&gt; 120,
                        Debug   =&gt; 0);
</pre>
<p>This will return &quot;undef&quot; if we failed to make the connection. It will &quot;die&quot; if bad arguments are passed: no hostname, unknown argument, etc.</p> <h2>METHODS</h2>
<p>Unless otherwise stated all methods return either a <i>true</i> or <i>false</i> value, with <i>true</i> meaning that the operation was a success. When a method states that it returns a value, failure will be returned as <i>undef</i> or an empty list.</p> <h3>define ( $word [, @dbs] )</h3>
<p>returns a reference to an array, whose members are lists, consisting of two elements: the dictionary name and the definition. If no dictionaries are specified, those set by <b>setDicts()</b> are used.</p> <h3>match ( $pattern, $strategy [, @dbs] )</h3>
<p>Looks for words which match $pattern according to the specified matching $strategy. Returns a reference to an array, each entry of which is a reference to a two-element array: database name, matching word.</p> <h3>dbs</h3>
<p>Returns a hash with information on the databases available on the DICT server. The keys are the short names, or identifiers, of the databases; the value is title of the database:</p>

<pre> %dbhash = $dict-&gt;dbs();
 print &quot;Available dictionaries:\n&quot;;
 while (($db, $title) = each %dbhash) {
     print &quot;$db : $title\n&quot;;
 }
</pre>
<p>This is the &quot;SHOW DATABASES&quot; command from RFC 2229.</p> <h3>dbInfo ( $dbname )</h3>
<p>Returns a string, containing description of the dictionary $dbname.</p> <h3>setDicts ( @dicts )</h3>
<p>Specify the dictionaries that will be searched during the successive <b>define()</b> or <b>match()</b> calls. Defaults to '*'. No existence checks are performed by this interface, so you'd better make sure the dictionaries you specify are on the server (e.g. by calling <b>dbs()</b>).</p> <h3>strategies</h3>
<p>returns an array, containing an ID of a matching strategy as a key and a verbose description as a value.</p>
<p>This method was previously called <b>strats()</b>; that name for the method is also currently supported, for backwards compatibility.</p> <h3>auth ( $USER, $PASSPHRASE )</h3>
<p>Attempt to authenticate the specified user, using the scheme described on page 18 of RFC 2229. The user should be known to the server, and $PASSPHRASE is a shared secret known only to the server and the user.</p>
<p>For example, if you were using dictd from dict.org, your configuration file might include the following:</p>

<pre> database private {
     data  &quot;/usr/local/dictd/db/private.dict.dz&quot;
     index &quot;/usr/local/dictd/db/private.index&quot;
     access { user connor }
 }
 user connor &quot;there can be only one&quot;
</pre>
<p>To be able to access this database, you'd write something like the following:</p>

<pre> $dict = Net::Dict-&gt;new('dict.foobar.com');
 $dict-&gt;auth('connor', 'there can be only one');
</pre>
<p>A subsequent call to the &quot;databases&quot; method would reveal the &quot;private&quot; database now accessible. Not all servers support the AUTH extension; you can check this with the <b>has_capability()</b> method, described below.</p> <h3>serverInfo</h3>
<p>Returns a string, containing the information about the server, provided by the server:</p>

<pre> print &quot;Server Info:\n&quot;;
 print $dict-&gt;serverInfo(), &quot;\n&quot;;
</pre>
<p>This is the &quot;SHOW SERVER&quot; command from RFC 2229.</p> <h3>dbTitle ( $DBNAME )</h3>
<p>Returns the title string for the specified database. This is the same string returned by the &quot;dbs()&quot; method for all databases.</p> <h3>capabilities</h3>
<p>Returns a list of the capabilities supported by the DICT server, as described on pages 7 and 8 of RFC 2229.</p> <h3>has_capability ( $cap_name )</h3>
<p>Returns true (non-zero) if the DICT server supports the specified capability; false (zero) otherwise. Eg</p>

<pre> if ($dict-&gt;has_capability('auth')) {
     $dict-&gt;auth('genie', 'open sesame');
 }
</pre> <h3>status</h3>
<p>Send the STATUS command to the DICT server, which will return some server-specific timing or debugging information. This may be useful when debugging or tuning a DICT server, but probably won't be of interest to most users.</p> <h2>KNOWN BUGS AND LIMITATIONS</h2>
<ul> <li>Need to add methods for getting lists of databases and strategies in the order they're returned by the remote server. Suggested by Aleksey Cheusov.</li> <li>The following DICT commands are not currently supported:  <pre> OPTION MIME
    </pre> </li> <li>No support for firewalls at the moment.</li> <li>Site-wide configuration isn't supported. Previous documentation suggested that it was.</li> <li>Currently no way to specify that results of define and match should be in HTML. This was also previously a config option for the constructor, but it didn't do anything.</li>
</ul> <h2>EXAMPLES</h2>
<p>The distribution includes two example DICT clients: <b>dict</b> is a basic command-line client, and <b>tkdict</b> is a GUI-based client, created using Perl/Tk.</p>
<p>The <b>examples</b> directory of the Net-Dict distribution includes two basic examples. &quot;simple.pl&quot; illustrates basic use of the module, and &quot;portuguese.pl&quot; demos use of an English to Portuguese dictionary. Thanks to Jose Joao Dias de Almeida for the examples.</p> <h2>SEE ALSO</h2>
<p>RFC 2229 &lt;https://tools.ietf.org/html/rfc2229&gt; - the internet document which defines the DICT protocol.</p>
<p>Net::Cmd - a module which provides methods for a network command class, such as Net::FTP, Net::SMTP, as well as Net::Dict. Part of the libnet distribution, available from CPAN.</p>
<p>Digest::MD5 - you'll need this module if you want to use the <b>auth</b> method.</p>
<p>dict.org &lt;http://www.dict.org&gt; - the home page for the DICT effort; has links to other resources, including other libraries and clients, and &quot;dictd&quot;, the reference DICT server.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilbowers/Net-Dict&gt;</p> <h2>AUTHOR</h2>
<p>The first version of Net::Dict was written by Dmitry Rubinstein &lt;dimrub@wisdom.weizmann.ac.il&gt;, using Net::FTP and Net::SMTP as a pattern and a model for imitation.</p>
<p>The module was extended, and is now maintained, by Neil Bowers &lt;neil@bowers.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002-2014 Neil Bowers. All rights reserved.</p>
<p>Copyright (C) 2001 Canon Research Centre Europe, Ltd.</p>
<p>Copyright (c) 1998 Dmitry Rubinstein. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
