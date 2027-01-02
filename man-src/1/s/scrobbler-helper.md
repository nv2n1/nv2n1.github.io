---
title: "scrobbler-helper(1)"
name: "scrobbler-helper"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scrobbler-helper/"
description: "scrobbler-helper – submit a track to AudioScrobbler"
---

<p>scrobbler-helper – submit a track to AudioScrobbler</p> <h2>SYNOPSIS</h2>
<pre><code> scrobbler-helper [-nv] [-e encoding] [-f configfile] -P progname
   -V progver title artist album year comment genre length</code></pre><h2>DESCRIPTION</h2>
<p>The <b>scrobbler-helper</b> utility uses the &quot;Audio::Scrobbler&quot; module to submit a single track's information to Last.fm's AudioScrobbler - http://www.audioscrobbler.com/. It requires the program (plug-in) name and version to be specified on the command line, and also requires all seven track attributes, although some of them may be omitted by supplying empty strings.</p>
<p>The following command-line options are recognized:</p>
<dl> 
<dt>-e encoding</dt> 
<dd>Specify the character encoding of the track info, if it is neither UTF-8 nor the one specified via <b>default_encoding</b> in the configuration file.</dd> 
<dt>-f configfile</dt> 
<dd>Specify a different configuration file, not ~/.scrobbler-helper.conf.</dd> 
<dt>-n</dt> 
<dd>Do not actually perform the handshake and submission (sets the &quot;Audio::Scrobbler&quot; <b>&quot;fake&quot;</b> option).</dd> 
<dt>-P progname</dt> 
<dd>Specify the name of the AudioScrobbler plug-in submitting the data. This option is <b>mandatory</b>!</dd> 
<dt>-v</dt> 
<dd>Verbose operation - display diagnostic messages to the standard output (sets the &quot;Audio::Scrobbler&quot; <b>&quot;verbose&quot;</b> option).</dd> 
<dt>-V progver</dt> 
<dd>Specify the version of the AudioScrobbler plug-in submitting the data. This option is <b>mandatory</b>!</dd>
</dl>
<p>Besides the command line, the <b>scrobbler-helper</b> utility also retrieves information from a per-user configuration file, usually ~/.scrobbler-helper.conf; it is a INI-style file, which must contain a secion named <b>&quot;global&quot;</b>. The following variables are recognized, with <b>username</b> and <b>password</b> being mandatory:</p>
<ul> <li>default_encoding <p>The encoding to assume for the track info, if none is supplied with the <b>-e</b> command-line option. If neither <b>-e</b> is given on the command line nor <b>default_encoding</b> specified in the configuration file, the <b>scrobbler-helper</b> utility assumes UTF-8.</p> </li> <li>fix_track_name <p>A boolean flag specifying whether to do some trivial fixes on the song name before submitting it. Currently, this only removes a &quot;DD. &quot; sequence at the start of the name, where 'D' is a digit.</p> <p>The values &quot;on&quot;, &quot;true&quot;, &quot;yes&quot;, and 1 are considered to be true.</p> </li> <li>password <p>The password for the AudioScrobbler account.</p> </li> <li>username <p>The username for the AudioScrobbler account.</p> </li>
</ul>

<pre>  [global]
  username=jrandomlistener
  password=mylittlesecret
  # Optional (the default is UTF-8)
  default_encoding=windows-1251
  # Optional (the default is &quot;no&quot;)
  fix_track_name=yes
</pre> <h2>TODO</h2>
<ul> <li>Command-line options, so people don't have to submit everything...</li> <li>Storing and caching of unsuccessful submissions for later retrying.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>Audio::Scrobbler</b></p>
<ul> <li>http://www.last.fm/</li> <li>http://www.audioscrobbler.com/</li> <li>http://www.audioscrobbler.net/</li>
</ul>
<p>The home site of the &quot;Audio::Scrobbler&quot; module is http://devel.ringlet.net/audio/Audio-Scrobbler/</p> <h2>AUTHOR</h2>
<p>Peter Pentchev, &lt;roam@ringlet.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005, 2006 by Peter Pentchev.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
<p>$Id: scrobbler-helper 88 2006-01-02 09:16:32Z roam $</p>
