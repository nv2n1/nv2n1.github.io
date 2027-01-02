---
title: "Transmission::Client(3)"
name: "transmission-client"
section: "3"
letter: "t"
url: "/docs/linux/man/3-transmission-client/"
description: "Transmission::Client – Interface to Transmission"
---

<p>Transmission::Client – Interface to Transmission</p> <h2>VERSION</h2>
<p>0.0806</p> <h2>DESCRIPTION</h2>
<p>Transmission::Client is the main module in a collection of modules to communicate with Transmission. Transmission is a cross-platform BitTorrent client that is:</p>
<ul> <li>Easy</li> <li>Lean</li> <li>Native</li> <li>Powerful</li> <li>Free</li>
</ul>
<p>If you want to communicate with &quot;transmission-daemon&quot;, this is a module which can help you with that.</p>
<p>The documentation is half copy/paste from the Transmission RPC spec: &lt;https://trac.transmissionbt.com/browser/trunk/extras/rpc-spec.txt&gt;</p>
<p>This module differs from P2P::Transmission in (at least) two ways: This one use Moose and it won't die. The latter is especially annoying in the constructor.</p> <h2>SYNOPSIS</h2>
<pre><code> use Transmission::Client;
 my $client = Transmission::Client-&gt;new;
 my $torrent_id = 2;
 my $data = base64_encoded_data();
 $client-&gt;add(metainfo =&gt; $data) or confess $client-&gt;error;
 $client-&gt;remove($torrent_id) or confess $client-&gt;error;
 for my $torrent (@{ $client-&gt;torrents }) {
    print $torrent-&gt;name, "\n";
    for my $file (@{ $torrent-&gt;files }) {
        print "&gt; ", $file-&gt;name, "\n";
    }
 }
 print $client-&gt;session-&gt;download_dir, "\n";</code></pre><h2>FAULT HANDLING</h2>
<p>In 0.06 Transmission::Client can be constructed with &quot;autodie&quot; set to true, to make this object confess instead of just setting &quot;error&quot;. Example:</p>

<pre>    my $client = Transmission::Client-&gt;new(autodie =&gt; 1);
    eval {
        $self-&gt;add(filename =&gt; 'foo.torrent');
    } or do {
        # add() failed...
    };
</pre> <h2>SEE ALSO</h2>
<p>Transmission::AttributeRole Transmission::Session Transmission::Torrent Transmission::Utils</p> <h2>ATTRIBUTES</h2> <h3>url</h3>
<pre> $str = $self-&gt;url;
</pre>
<p>Returns an URL to where the Transmission rpc api is. Default value is &quot;http://localhost:9091/transmission/rpc&quot;;</p> <h3>error</h3>
<pre> $str = $self-&gt;error;
</pre>
<p>Returns the last error known to the object. All methods can return empty list in addition to what specified. Check this attribute if so happens.</p>
<p>Like &quot;autodie&quot;? Create your object with &quot;autodie&quot; set to true and this module will throw exceptions in addition to setting this variable.</p> <h3>username</h3>
<pre> $str = $self-&gt;username;
</pre>
<p>Used to authenticate against Transmission.</p> <h3>password</h3>
<pre> $str = $self-&gt;password;
</pre>
<p>Used to authenticate against Transmission.</p> <h3>timeout</h3>
<pre> $int = $self-&gt;timeout;
</pre>
<p>Number of seconds to wait for RPC response.</p> <h3>session</h3>
<pre> $session_obj = $self-&gt;session;
 $stats_obj = $self-&gt;stats;
</pre>
<p>Returns an instance of Transmission::Session. &quot;stats()&quot; is a proxy method on &quot;session&quot;.</p> <h3>torrents</h3>
<pre> $array_ref = $self-&gt;torrents;
 $self-&gt;clear_torrents;
</pre>
<p>Returns an array-ref of Transmission::Torrent objects. Default value is a full list of all known torrents, with as little data as possible read from Transmission. This means that each request on a attribute on an object will require a new request to Transmission. See &quot;read_torrents&quot; for more information.</p> <h3>version</h3>
<pre> $str = $self-&gt;version;
</pre>
<p>Get Transmission version.</p> <h3>session_id</h3>
<pre> $self-&gt;session_id($str);
 $str = $self-&gt;session_id;
</pre>
<p>The session ID used to communicate with Transmission.</p> <h2>METHODS</h2> <h3>add</h3>
<pre> $bool = $self-&gt;add(%args);
 key              | value type | description
 -----------------+------------+------------------------------------
 download_dir     | string     | path to download the torrent to
 filename         | string     | filename or URL of the .torrent file
 metainfo         | string     | torrent content
 paused           | boolean    | if true, don't start the torrent
 peer_limit       | number     | maximum number of peers
</pre>
<p>Either &quot;filename&quot; or &quot;metainfo&quot; MUST be included. All other arguments are optional.</p>
<p>See &quot;3.4 Adding a torrent&quot; from &lt;https://trac.transmissionbt.com/browser/trunk/extras/rpc-spec.txt&gt;</p> <h3>remove</h3>
<pre> $bool = $self-&gt;remove(%args);
 key                | value type | description
 -------------------+------------+------------------------------------
 ids                | array      | torrent list, as described in 3.1
 delete_local_data  | boolean    | delete local data. (default: false)
</pre>
<p>&quot;ids&quot; can also be the string &quot;all&quot;. &quot;ids&quot; is required.</p>
<p>See &quot;3.4 Removing a torrent&quot; from &lt;https://trac.transmissionbt.com/browser/trunk/extras/rpc-spec.txt&gt;</p> <h3>move</h3>
<pre> $bool = $self-&gt;move(%args);
 string      | value type | description
 ------------+------------+------------------------------------
 ids         | array      | torrent list, as described in 3.1
 location    | string     | the new torrent location
 move        | boolean    | if true, move from previous location.
             |            | otherwise, search &quot;location&quot; for files
</pre>
<p>&quot;ids&quot; can also be the string &quot;all&quot;. &quot;ids&quot; and &quot;location&quot; is required.</p>
<p>See &quot;3.5 moving a torrent&quot; from &lt;https://trac.transmissionbt.com/browser/trunk/extras/rpc-spec.txt&gt;</p> <h3>start</h3>
<pre> $bool = $self-&gt;start($ids);
</pre>
<p>Will start one or more torrents. $ids can be a single int, an array of ints or the string &quot;all&quot;.</p> <h3>stop</h3>
<pre> $bool = $self-&gt;stop($ids);
</pre>
<p>Will stop one or more torrents. $ids can be a single int, an array of ints or the string &quot;all&quot;.</p> <h3>verify</h3>
<pre> $bool = $self-&gt;stop($ids);
</pre>
<p>Will verify one or more torrents. $ids can be a single int, an array of ints or the string &quot;all&quot;.</p> <h3>read_torrents</h3>
<pre> @list = $self-&gt;read_torrents(%args);
 $array_ref = $self-&gt;read_torrents(%args);
 key         | value type | description
 ------------+------------+------------------------------------
 ids         | array      | optional torrent list, as described in 3.1.
 lazy_read   |            | will create objects with as little data as possible.
</pre>
<dl> 
<dt>List context</dt> 
<dd>Returns a list of Transmission::Torrent objects and sets the &quot;torrents&quot; attribute.</dd> 
<dt>Scalar context</dt> 
<dd>Returns an array-ref of Transmission::Torrent.</dd>
</dl> <h3>rpc</h3>
<pre> $any = $self-&gt;rpc($method, %args);
</pre>
<p>Communicate with backend. This methods is meant for internal use.</p> <h3>read_all</h3>
<pre> 1 == $self-&gt;read_all;
</pre>
<p>This method will try to populate ALL torrent, session and stats information, using three requests.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>COPYRIGHT AND AUTHORS</h2>
<p>Copyright 2009-2019 by Transmission::Client contributors</p>
<p>See &quot;git log --format=&quot;%aN &lt;%aE&gt;&quot; | sort | uniq&quot; in the git repository for the reference list of contributors.</p> <h3>CONTRIBUTORS</h3>
<ul> <li>Jan Henning Thorsen (original author)</li> <li>Olof Johansson (current maintainer)</li> <li>Andrew Fresh</li> <li>Yanick Champoux</li>
</ul>
