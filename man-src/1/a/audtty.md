---

title: "audtty(1)"
name: "audtty"
section: "1"
letter: "a"
url: "/docs/linux/man/1-audtty/"
description: "audtty – Control Audacious from the command line with a friendly ncurses interface"
---

<p>audtty – Control Audacious from the command line with a friendly ncurses interface</p> <h2>SYNOPSIS</h2>
<pre><code>audtty [&lt;-|+&gt;ahlntV] [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>audtty is a simple application for controlling Audacious from the command line. It is designed to make common, simple tasks fast and easy to do. It is operated using arrow keys and standard Audacious keys, to make it easy and intuitive to learn.</p> <h2>OPTIONS</h2>
<p>To negate a short option, use '<b>+</b>' instead of '<b>-</b>' (e.g. <b>+a</b>). <br/> Long-options are negated with <b>no-</b>, (e.g. <b>--no-read-all</b>).</p>
<dl> 
<dt><b>The keys for basic control are as follows:</b></dt> 
<dd>+-----------------------+ <br/> | &lt;&lt; &gt; || o &gt;&gt; | <br/> +-----------------------+ <br/> z x c v b</dd> 
<dt><b>-a, --read-all</b></dt> 
<dd>Read all titles and lengths on startup (EXTREMELY SLOW) (default off).</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help message.</dd> 
<dt><b>-l, --length</b></dt> 
<dd>Show length of track in playlist (SLOW) (default on).</dd> 
<dt><b>-n, --numbers</b></dt> 
<dd>Show numbers in playlist (default on).</dd> 
<dt><b>-t, --title</b></dt> 
<dd>Read the title from ID3/ogg-tags (SLOW) (default on).</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information.</dd>
</dl>
<p>Tip: Things going slow? Try <b>audtty -ntl</b></p> <h2>KEYS</h2>
<dl> 
<dt><b>Arrow right/left</b></dt> 
<dd>Skip forward/backward 5 seconds.</dd> 
<dt><b>Arrow up/down</b></dt> 
<dd>Move up/down in the playlist or search results.</dd> 
<dt><b>Page up/down</b></dt> 
<dd>Scroll up/down one page in the playlist or search results.</dd> 
<dt><b>Enter</b></dt> 
<dd>Select and play file.</dd> 
<dt><b>Esc</b></dt> 
<dd>Exit from application, or, if in other dialog, go to main view.</dd> 
<dt><b>0 or +</b></dt> 
<dd>Increase volume.</dd> 
<dt><b>9 or -</b></dt> 
<dd>Decrease volume.</dd> 
<dt><b>a</b></dt> 
<dd>Open a file browser window.</dd> 
<dt><b>b</b></dt> 
<dd>Jump to next song.</dd> 
<dt><b>c</b></dt> 
<dd>Pause.</dd> 
<dt><b>d</b></dt> 
<dd>Remove currently selected item from playlist.</dd> 
<dt><b>j</b></dt> 
<dd>Search for file to jump to.</dd> 
<dt><b>L</b></dt> 
<dd>Add URI to playlist.</dd> 
<dt><b>q</b></dt> 
<dd>Exit from application.</dd> 
<dt><b>R</b></dt> 
<dd>Reload playlist.</dd> 
<dt><b>u</b></dt> 
<dd>Save playlist.</dd> 
<dt><b>v</b></dt> 
<dd>Stop</dd> 
<dt><b>x</b></dt> 
<dd>Play</dd> 
<dt><b>z</b></dt> 
<dd>Jump to previuos song</dd>
</dl> <h2>FILE BROWSER</h2>
<dl> 
<dt><b>Enter</b></dt> 
<dd>Will either add the current selection if it is a file, or change directories if it is a directory.</dd> 
<dt><b>a or A</b></dt> 
<dd>Will add selected file or directory to the playlist.</dd> 
<dt><b>q or Esc</b></dt> 
<dd>Exit back to the main playlist window.</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<dl> 
<dt><b>/etc/audtty.conf</b></dt> 
<dd>Global configuration file.</dd> 
<dt><b>$HOME/.audtty.conf</b></dt> 
<dd>Local configuration file, specific for each user. Can be used to override the global options.</dd>
</dl>
<p>The syntax of the configuration files are long options without the '--', one on each line.</p>
<dl> 
<dt><b>Example:</b></dt> 
<dd>numbers <br/> title <br/> length no-read-all</dd>
</dl> <h2>BUGS</h2>
<p>The xmms remote controlling library provides no good way of detecting changes in the playlist, and therefore <b>audtty</b> might need to be told to reload the playlist if songs are moved. Do so by pressing <b>L</b>. If the length of the playlist changes, <b>audtty</b> will assume the playlist has changed and reload the entire playlist to make sure it is correct.</p>
<p>Probably lots more.</p> <h2>AUTHORS</h2>
<pre>See /usr/share/doc/audtty/copyright for the list of authors.</pre> <h2>RESOURCES</h2>
<p>The audtty website can be found at &lt;http://audacious-media-player.org/Audtty&gt;</p>
<p>This man page was originally written by Knut Auvor Grythe &lt;audtty@auvor.no&gt;. Updated by Chris Taylor &lt;chris@code-monkeys.org&gt;.</p>
