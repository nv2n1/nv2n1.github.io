---
title: "idjc-run(1)"
name: "idjc-run"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idjc-run/"
description: "idjc-run – Launch the idjc main application"
---

<p>idjc-run – Launch the idjc main application</p> <h2>SYNOPSIS</h2>
<pre><code>idjc run [-h] [-d {true,false}] [-p profile_choice] [-j server_name]
[-S session_details] [--no-jack-connections] [-C]
[-c c [c ...]] [-V {off,private,public}] [-P p [p ...]]
[-s s [s ...]] [-x {1,2}]</code></pre><h2>DESCRIPTION</h2> <h3>General options</h3>
<p><b>-h, --help</b></p>
<p>Show a help message.</p>
<p><b>-d, --dialog</b>={true,false}</p>
<p>Whether to show the profile chooser dialog.</p>
<p><b>-p, --profile</b>=PROFILE</p>
<p>Which profile to run. Any profile other than default must currently exist.</p>
<p><b>-j, --jackserver</b>=SERVER</p>
<p>The named jack server to use.</p>
<p><b>-S, --session</b>=SESSIONINFO</p>
<p>See the session support section below for more details.</p>
<p><b>--no-jack-connections</b></p>
<p>A possibly useful option if you are using some kind of session manager. On startup idjc will not attempt to make any connections itself.</p>
<p><b>--no-default-jack-connections</b></p>
<p>No JACK ports will be connected except those listed in the session file. Naturally that means if the session file doesn't exist no connections will be made.</p> <h3>User interface options</h3>
<p><b>-c, --channels</b>=CHANNELS</p>
<p>Open the specified channels of a space separated list.</p>
<p><b>-V, --voip</b>=MODE</p>
<p>Select the specified VoIP mode.</p>
<p><b>-P, --players</b>=PLAYERS</p>
<p>Start the specified players of a space separated list. Valid options are numeric.</p>
<p><b>-s, --servers</b>=SERVERS</p>
<p>Start the specified servers of a space separated list. Valid options are numeric.</p>
<p><b>-x, --crossfader</b>={1,2}</p>
<p>Position the crossfader.</p> <h2>ENVIRONMENT</h2>
<p>If the <i>~/.jackdrc</i> file is not present unless otherwise configured with a tool like <i>ladiconf</i> or <i>QjackCtl</i> <b>idjc</b> will start but will be configured with a sample rate of 48000 which is suboptimal for streaming CD audio. It is recommended to create such a file by this method within a console or use the aforementioned tools which may require installation.</p>
<p><b>$</b> echo &quot;/usr/bin/jackd -d alsa -r 44100 -p 2048&quot; &gt; ~/.jackdrc</p>
<p>If you prefer to start the JACK sound server manually you can do so like this.</p>
<p><b>$</b> jackd -d alsa -r 44100 -p 2048</p>
<p>Refer to <b><a href="/docs/linux/man/1-jackd/">jackd</a></b>(1) for further details.</p>
<p><b>idjc</b> has native language support and takes account of the <i>LANG</i> and <i>LANGUAGE</i> environment variables.</p> <h2>SESSION SUPPORT</h2>
<p><b>idjc</b> supports Ladish [L0] and [L1] session modes. On the command line you could specify --session=L1, --session=L1:session-name, or --session=L1:session-name:/path/to/savedir. If a save path is supplied IDJC operates in session rather than profile mode. The default mode is L0:default which does periodic saving and also saves at exit. You may specify an alternate name or a session pathname for L0 mode also.</p>
<p>When using L1 mode in Gladish if you choose &quot;Studio/Save Studio&quot; or &quot;Project/Save Project&quot; from the main menu <b>idjc</b> will save the JACK connection configuration in the session file.</p> <h2>REPORTING BUGS</h2>
<p>Send your bug reports, feature requests, general comments, patches etc. to &lt;http://www.sourceforge.net/projects/idjc&gt;</p>
<p>You will need to make an account in order to post.</p>
<p>Report translation bugs to the appropriate translator whose details can be found in the 'Help/About' section of the <b>idjc</b> main menu.</p> <h2>SEE ALSO</h2>
<p>&lt;http://idjc.sourceforge.net&gt;</p>
<p><b>idjc</b>(1),<b> idjc-new</b>(1),<b> idjc-rm</b>(1)</p>
<p><b>idjc-ls</b>(1),<b> idjc-auto</b>(1),<b> idjc-noauto</b>(1)</p>
<p><b><a href="/docs/linux/man/1-jackd/">jackd</a></b>(1)</p>
