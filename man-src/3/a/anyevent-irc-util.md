---
title: "AnyEvent::IRC::Util(3)"
name: "anyevent-irc-util"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-irc-util/"
description: "AnyEvent::IRC::Util – Common utilities that help with IRC protocol handling"
---

<p>AnyEvent::IRC::Util – Common utilities that help with IRC protocol handling</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::IRC::Util qw/parse_irc_msg mk_msg/;
   my $msgdata = mk_msg (undef, PRIVMSG =&gt; "mcmanus", "my hands glow!");</code></pre><h2>FUNCTIONS</h2>
<p>These are some utility functions that might come in handy when handling the IRC protocol.</p>
<p>You can export these with eg.:</p>

<pre>   use AnyEvent::IRC::Util qw/parse_irc_msg/;
</pre>
<dl> 
<dt><b>parse_irc_msg ($ircline)</b></dt> 
<dd>This method parses the $ircline, which is one line of the IRC protocol without the trailing &quot;\015\012&quot;. <p>It returns a hash which has the following entries:</p> </dd>
</dl> <dl> 
<dt>prefix</dt> 
<dd>The message prefix.</dd> 
<dt>command</dt> 
<dd>The IRC command.</dd> 
<dt>params</dt> 
<dd>The parameters to the IRC command in a array reference, this includes the trailing parameter (the one after the ':' or the 14th parameter).</dd>
</dl> 
<dl> 
<dt><b>mk_msg ($prefix, </b><b>$command</b><b>, </b><b>@params</b><b>)</b></dt> 
<dd>This function assembles a IRC message. The generated message will look like (pseudo code!)  <pre>   :&lt;prefix&gt; &lt;command&gt; &lt;params&gt; :&lt;trail&gt;
    </pre> <p>Please refer to RFC 1459 how IRC messages normally look like.</p> <p>The prefix will be omitted if they are &quot;undef&quot;.</p> <p>Please note that only the last parameter may contain spaces, and if it contains spaces it will be quoted as the trailing part of the IRC message.</p> <p>NOTE: The trailing &quot;\015\012&quot; is NOT added by this function!</p> <p>EXAMPLES:</p>  <pre>   mk_msg (undef, &quot;PRIVMSG&quot;, &quot;magnus&quot;, &quot;you suck!&quot;);
   # will return: &quot;PRIVMSG magnus :you suck!&quot;
   mk_msg (undef, &quot;PRIVMSG&quot;, &quot;magnus&quot;, &quot;Hi!&quot;);
   # will return: &quot;PRIVMSG magnus :Hi!&quot;
   mk_msg (undef, &quot;JOIN&quot;, &quot;#test&quot;);
   # will return: &quot;JOIN #test&quot;
    </pre> </dd> 
<dt><b>decode_ctcp ($data)</b></dt> 
<dd>This function decodes CTCP messages contained in an IRC message. $data should be the last parameter of a IRC PRIVMSG or NOTICE. <p>It will first unescape the lower layer, extract CTCP messages and then return a list with two elements: the line without the CTCP messages and an array reference which contains array references of CTCP messages. Those CTCP message array references will have the CTCP message tag as first element (eg. &quot;VERSION&quot;) and the rest of the CTCP message as the second element.</p> </dd> 
<dt><b>encode_ctcp (@msg)</b></dt> 
<dd>This function encodes a CTCP message for the transmission via the NOTICE or PRIVMSG command. @msg is an array of strings or array references. If an array reference occurs in the @msg array it's first element will be interpreted as CTCP TAG (eg. one of PING, VERSION, .. whatever) the rest of the array ref will be appended to the tag and separated by spaces. <p>All parts of the message will be concatenated and lowlevel quoted. That means you can embed _any_ character from 0 to 255 in this message (that's what the lowlevel quoting allows).</p> </dd> 
<dt><b>filter_colors ($line)</b></dt> 
<dd>This function will filter out any mIRC colors and (most) ansi escape sequences. Unfortunately the mIRC color coding will destroy improper colored numbers. So this function may destroy the message in some occasions a bit.</dd> 
<dt><b>split_prefix ($prefix)</b></dt> 
<dd>This function splits an IRC user prefix as described by RFC 2817 into the three parts: nickname, user and host. Which will be returned as a list with that order. <p>$prefix can also be a hash like it is returned by &quot;parse_irc_msg&quot;.</p> </dd> 
<dt><b>is_nick_prefix ($prefix)</b></dt> 
<dd>Returns true if the prefix is a nick prefix, containing user and host.</dd> 
<dt><b>join_prefix ($nick, </b><b>$user</b><b>, </b><b>$host</b><b>)</b></dt> 
<dd>Joins $nick, $user and $host together to form a prefix.</dd> 
<dt><b>prefix_nick ($prefix)</b></dt> 
<dd>A shortcut to extract the nickname from the $prefix. <p>$prefix can also be a hash like it is returned by &quot;parse_irc_msg&quot;.</p> </dd> 
<dt><b>prefix_user ($prefix)</b></dt> 
<dd>A shortcut to extract the username from the $prefix. <p>$prefix can also be a hash like it is returned by &quot;parse_irc_msg&quot;.</p> </dd> 
<dt><b>prefix_host ($prefix)</b></dt> 
<dd>A shortcut to extract the hostname from the $prefix. <p>$prefix can also be a hash like it is returned by &quot;parse_irc_msg&quot;.</p> </dd> 
<dt><b>rfc_code_to_name ($code)</b></dt> 
<dd>This function is a interface to the internal mapping or numeric replies to the reply name in RFC 2812 (which you may also consult). <p>$code is returned if no name for $code exists (as some server may extended the protocol).</p> </dd> 
<dt>my (@lines) = split_unicode_string ($encoding, $string, $maxlinebytes)</dt> 
<dd>This function splits up $string into multiple @lines which are not longer than $maxlinebytes bytes. Encoding can be given in $encoding. (eg. 'utf-8'). But the output will not be encoded. <p>This function takes care that your characters are not garbled.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex@ta-sa.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>Internet Relay Chat Client To Client Protocol from February 2, 1997 http://www.invlogic.com/irc/ctcp.html</p>
<p>RFC 1459 - Internet Relay Chat: Client Protocol</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2009 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
