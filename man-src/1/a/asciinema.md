---

title: "asciinema(1)"
name: "asciinema"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asciinema/"
description: "asciinema – terminal session recorder"
---

<p><b>asciinema</b> - terminal session recorder</p> <h2>SYNOPSIS</h2>
<p>asciinema --version</p><p>asciinema command [options] [args]</p><h2>DESCRIPTION</h2>
<p>asciinema lets you easily record terminal sessions, replay them in a terminal as well as in a web browser and share them on the web. asciinema is Free and Open Source Software licensed under the GNU General Public License v3.</p> <h2>COMMANDS</h2>
<p>asciinema is composed of multiple commands, similar to git, apt-get or brew.</p>
<p>When you run <b>asciinema</b> with no arguments a help message is displayed, listing all available commands with their options.</p> <h3>rec [<i>filename</i>]</h3>
<p>Record terminal session.</p>
<p>By running <b>asciinema rec [filename]</b> you start a new recording session. The command (process) that is recorded can be specified with <b>-c</b> option (see below), and defaults to <b>$SHELL</b> which is what you want in most cases.</p>
<p>You can temporarily pause recording of terminal by pressing Ctrl+\. This is useful when you want to execute some commands during the recording session that should not be captured (e.g. pasting secrets). Resume by pressing Ctrl+\ again.</p>
<p>Recording finishes when you exit the shell (hit Ctrl+D or type exit). If the recorded process is not a shell then recording finishes when the process exits.</p>
<p>If the <i>filename</i> argument is omitted then (after asking for confirmation) the resulting asciicast is uploaded to asciinema-server (https://github.com/asciinema/asciinema-server) (by default to asciinema.org), where it can be watched and shared.</p>
<p>If the <i>filename</i> argument is given then the resulting recording (called asciicast) is saved to a local file. It can later be replayed with <b>asciinema play &lt;filename&gt;</b> and/or uploaded to asciinema server with <b>asciinema upload &lt;filename&gt;</b>.</p>
<p><b>ASCIINEMA_REC=1</b> is added to recorded process environment variables. This can be used by your shell’s config file (.bashrc, .zshrc) to alter the prompt or play a sound when the shell is being recorded.</p>
<dl> 
<dt>Available options:</dt> 

</dl> <dl> 
<dt>--stdin</dt> 
<dd>Enable stdin (keyboard) recording (see below)</dd> 
<dt>--append</dt> 
<dd>Append to existing recording</dd> 
<dt>--raw</dt> 
<dd>Save raw STDOUT output, without timing information or other metadata</dd> 
<dt>--overwrite</dt> 
<dd>Overwrite the recording if it already exists</dd> 
<dt>-c, --command=&lt;command&gt;</dt> 
<dd>Specify command to record, defaults to <b>$SHELL</b></dd> 
<dt>-e, --env=&lt;var-names&gt;</dt> 
<dd>List of environment variables to capture, defaults to <b>SHELL,TERM</b></dd> 
<dt>-t, --title=&lt;title&gt;</dt> 
<dd>Specify the title of the asciicast</dd> 
<dt>-i, --idle-time-limit=&lt;sec&gt;</dt> 
<dd>Limit recorded terminal inactivity to max &lt;sec&gt; seconds</dd> 
<dt>--cols=&lt;n&gt;</dt> 
<dd>Override terminal columns for recorded process</dd> 
<dt>--rows=&lt;n&gt;</dt> 
<dd>Override terminal rows for recorded process</dd> 
<dt>-y, --yes</dt> 
<dd>Answer “yes” to all prompts (e.g. upload confirmation)</dd> 
<dt>-q, --quiet</dt> 
<dd>Be quiet, suppress all notices/warnings (implies <b>-y</b>)</dd>
</dl> <p>Stdin recording allows for capturing of all characters typed in by the user in the currently recorded shell. This may be used by a player (e.g. asciinema-player (https://github.com/asciinema/asciinema-player)) to display pressed keys. Because it’s basically a key-logging (scoped to a single shell instance), it’s disabled by default, and has to be explicitly enabled via <b>–stdin</b> option.</p> <h3>play &lt;<i>filename</i>&gt;</h3>
<p>Replay recorded asciicast in a terminal.</p>
<p>This command replays a given asciicast (as recorded by <b>rec</b> command) directly in your terminal. The asciicast can be read from a file or from <i>stdin</i><i></i> (`-'):</p>
<p>Playing from a local file:</p>
<dl> 
 
<dd> <pre>asciinema play /path/to/asciicast.cast
    </pre> </dd>
</dl>
<p>Playing from HTTP(S) URL:</p>
<dl> 
 
<dd> <pre>asciinema play https://asciinema.org/a/22124.cast
asciinema play http://example.com/demo.cast
    </pre> </dd>
</dl>
<p>Playing from asciicast page URL (requires &lt;link rel=&quot;alternate&quot; type=&quot;application/x-asciicast&quot; href=&quot;/my/ascii.cast&quot;&gt; in page’s HTML):</p>
<dl> 
 
<dd> <pre>asciinema play https://asciinema.org/a/22124
asciinema play http://example.com/blog/post.html
    </pre> </dd>
</dl>
<p>Playing from stdin:</p>
<dl> 
 
<dd> <pre>cat /path/to/asciicast.cast | asciinema play -
ssh user@host cat asciicast.cast | asciinema play -
    </pre> </dd>
</dl>
<p>Playing from IPFS:</p>
<dl> 
 
<dd> <pre>asciinema play dweb:/ipfs/QmNe7FsYaHc9SaDEAEXbaagAzNw9cH7YbzN4xV7jV1MCzK/ascii.cast
    </pre> </dd>
</dl>
<dl> 
<dt>Available options:</dt> 

</dl> <dl> 
<dt>-i, --idle-time-limit=&lt;sec&gt;</dt> 
<dd>Limit replayed terminal inactivity to max &lt;sec&gt; seconds (can be fractional)</dd> 
<dt>-s, --speed=&lt;factor&gt;</dt> 
<dd>Playback speed (can be fractional)</dd>
</dl> <dl> 
<dt>While playing the following keyboard shortcuts are available:</dt> 

</dl> <dl> 
<dt><i>Space</i><i></i></dt> 
<dd>Toggle pause</dd> 
<dt><i>.</i><i></i></dt> 
<dd>Step through a recording a frame at a time (when paused)</dd> 
<dt><i>Ctrl+C</i><i></i></dt> 
<dd>Exit</dd>
</dl> <p>Recommendation: run `asciinema play' in a terminal of dimensions not smaller than the one used for recording as there’s no “transcoding” of control sequences for the new terminal size.</p> <h3>cat &lt;<i>filename</i>&gt;</h3>
<p>Print full output of recorded asciicast to a terminal.</p>
<p>While <b>asciinema play </b> replays the recorded session using timing information saved in the asciicast, <b>asciinema cat </b> dumps the full output (including all escape sequences) to a terminal immediately.</p>
<p><b>asciinema cat existing.cast &gt;output.txt</b> gives the same result as recording via <b>asciinema rec --raw output.txt</b>.</p> <h3>upload &lt;<i>filename</i>&gt;</h3>
<p>Upload recorded asciicast to asciinema.org site.</p>
<p>This command uploads given asciicast (recorded by <b>rec</b> command) to asciinema.org, where it can be watched and shared.</p>
<p><b>asciinema rec demo.cast</b> + <b>asciinema play demo.cast</b> + <b>asciinema upload demo.cast</b> is a nice combo if you want to review an asciicast before publishing it on asciinema.org.</p> <h3>auth</h3>
<p>Link and manage your install ID with your asciinema.org user account.</p>
<p>If you want to manage your recordings (change title/theme, delete) at asciinema.org you need to link your “install ID” with your asciinema.org user account.</p>
<p>This command displays the URL to open in a web browser to do that. You may be asked to log in first.</p>
<p>Install ID is a random ID (UUID v4 (https://en.wikipedia.org/wiki/Universally_unique_identifier)) generated locally when you run asciinema for the first time, and saved at <b>$HOME/.config/asciinema/install-id</b>. It’s purpose is to connect local machine with uploaded recordings, so they can later be associated with asciinema.org account. This way we decouple uploading from account creation, allowing them to happen in any order.</p>
<p>Note: A new install ID is generated on each machine and system user account you use asciinema on. So in order to keep all recordings under a single asciinema.org account you need to run <b>asciinema auth</b> on all of those machines. If you’re already logged in on asciinema.org website and you run `asciinema auth' from a new computer then this new device will be linked to your account.</p>
<p>While you CAN synchronize your config file (which keeps the API token) across all your machines so all use the same token, that’s not necessary. You can assign new tokens to your account from as many machines as you want.</p>
<p>Note: asciinema versions prior to 2.0 confusingly referred to install ID as “API token”.</p> <h2>EXAMPLES</h2>
<p>Record your first session:</p>
<dl> 
 
<dd> <pre>asciinema rec first.cast
    </pre> </dd>
</dl>
<p>End your session:</p>
<dl> 
 
<dd> <pre>exit
    </pre> </dd>
</dl>
<p>Now replay it with double speed:</p>
<dl> 
 
<dd> <pre>asciinema play -s 2 first.cast
    </pre> </dd>
</dl>
<p>Or with normal speed but with idle time limited to 2 seconds:</p>
<dl> 
 
<dd> <pre>asciinema play -i 2 first.cast
    </pre> </dd>
</dl>
<p>You can pass <b>-i 2</b> to <b>asciinema rec</b> as well, to set it permanently on a recording. Idle time limiting makes the recordings much more interesting to watch, try it.</p>
<p>If you want to watch and share it on the web, upload it:</p>
<dl> 
 
<dd> <pre>asciinema upload first.cast
    </pre> </dd>
</dl>
<p>The above uploads it to &lt;https://asciinema.org&gt;, which is a default asciinema-server (&lt;https://github.com/asciinema/asciinema-server&gt;) instance, and prints a secret link you can use to watch your recording in a web browser.</p>
<p>You can record and upload in one step by omitting the filename:</p>
<dl> 
 
<dd> <pre>asciinema rec
    </pre> </dd>
</dl>
<p>You’ll be asked to confirm the upload when the recording is done, so nothing is sent anywhere without your consent.</p> <h3>Tricks</h3>
<dl> 
<dt>Record slowly, play faster:</dt> 
<dd>First record a session where you can take your time to type slowly what you want to show in the recording:</dd>
<dd> <pre>asciinema rec initial.cast
    </pre> </dd></dl>
<p>Then record the replay of `initial.cast' as `final.cast', but with five times the initially recorded speed, with all pauses capped to two seconds and with a title set as “My fancy title”::</p>
<dl> 
 
<dd> <pre>asciinema rec -c &quot;asciinema play -s 5 -i 2 initial.cast&quot; -t &quot;My fancy title&quot; final.cast
    </pre> </dd>
</dl> <dl> 
<dt>Play from <i>stdin</i><i></i>:</dt> 

</dl> <p>cat /path/to/asciicast.json | asciinema play -</p> <dl> 
<dt>Play file from remote host accessible with SSH:</dt> 

</dl> <p>ssh user@host cat /path/to/asciicat.json | asciinema play -</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>ASCIINEMA_API_URL</b></dt> 
<dd>This variable allows overriding asciinema-server URL (which defaults to https://asciinema.org) in case you’re running your own asciinema-server instance.</dd> 
<dt><b>ASCIINEMA_CONFIG_HOME</b></dt> 
<dd>This variable allows overriding config directory location. Default location is $XDG_CONFIG_HOME/asciinema (when $XDG_CONFIG_HOME is set) or $HOME/.config/asciinema.</dd>
</dl> <h2>BUGS</h2>
<p>See GitHub Issues: &lt;https://github.com/asciinema/asciinema/issues&gt;</p> <h2>MORE RESOURCES</h2>
<p>More documentation is available on the asciicast.org website and its GitHub wiki:</p>
<dl> 
<dt>•</dt> 
<dd>Web: asciinema.org/docs/ (https://asciinema.org/docs/)</dd> 
<dt>•</dt> 
<dd>Wiki: github.com/asciinema/asciinema/wiki (https://github.com/asciinema/asciinema/wiki)</dd> 
<dt>•</dt> 
<dd>IRC: Channel on Libera.Chat (https://web.libera.chat/gamja/#asciinema)</dd> 
<dt>•</dt> 
<dd>Twitter: @asciinema (https://twitter.com/asciinema)</dd>
</dl> <h2>AUTHORS</h2>
<p>asciinema’s lead developer is Marcin Kulik.</p>
<p>For a list of all contributors look here: &lt;https://github.com/asciinema/asciinema/contributors&gt;</p>
<p>This Manual Page was written by Marcin Kulik with help from Kurt Pfeifle.</p>
