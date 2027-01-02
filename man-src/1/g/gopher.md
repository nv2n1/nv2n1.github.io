---
title: "gopher(1)"
name: "gopher"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gopher/"
description: "gopher – connect to gopher document server"
---

<p>gopher – connect to gopher document server</p> <h2>SYNOPSIS</h2>
<pre><code>gopher [-sSbDr] [-t title] [-p path] [-T type] [-i search term] [hostnameorurl] [port]</code></pre><h2>DESCRIPTION</h2>
<p>The gopher client is used to talk to gopher servers. Once you have started the gopher client, help on using it is available by pressing the <b>?</b> key.</p>
<p>The Internet Gopher is a distributed document delivery service. It allows a neophyte user to access various types of data residing on multiple hosts in a seamless fashion. This is accomplished by presenting the user a hierarchical arrangement of documents and by using a client-server communications model. The Internet Gopher Server accepts simple queries, and responds by sending the client a document.</p>
<p>The [hostname] of a gopher server may be specified at startup; if omitted, the default server for your site is used. You may also specify a URL (Uniform Resource Locator) for this argument.</p>
<p>The [Port_number] of the server host may be specified at startup; if omitted you will use the default port specified at your site. The more or less standard and accepted Gopher port number on the Internet is 70.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-b</dt> 
<dd>starts the client on the bookmark page.</dd>
</dl>
<p>The next few options are for more advanced users who want to start at a location other than the default, or to set up special aliases or shell-scripts to point the gopher client to seperate places.</p>
<dl> 
<dt><b>-p</b><i> path</i></dt> 
<dd>specify a specific selector string to send to the gopher server on startup.</dd> 
<dt><b>-T</b><i> type</i></dt> 
<dd>let the client know what type of object the <i>-p</i> option is pointing at.</dd> 
<dt><b>-i</b><i> search term</i></dt> 
<dd>tell the client what to search for in the object defined by the <i>-p </i>and<i> -T 7</i> options.</dd> 
<dt><b>-t</b><i> title</i></dt> 
<dd>set the title of the initial screen for the gopher client.  </dd>
</dl>
<p>The last few options aren't really of interest to regular users, but are provided for system administrators who waht to provide a secure client, or who need to debug a client.</p>

<dl> 
<dt><b>-s</b> or <b>-S</b></dt> 
<dd>&quot;secure mode&quot; which means that you can't save or print the files that you browse. -s is for users without an account, while -S assumes the user has an account on this machine. One security feature is forced on, regardless of the state of these options, if the name of the user's shell ends in rsh; the 'O' (options) command is disabled so the user cannot select a shell as an application.</dd> 
<dt><b>-r</b></dt> 
<dd>tells the client that its user is remote.</dd> 
<dt><b>-D</b></dt> 
<dd>turns on the copius debugging output  </dd>
</dl> <h2>In-Session Options</h2>
<p>Press return or the right arrow key on the mini keypad to view a document or enter a directory.</p>

<p>Press Control/W, Control/R, or Control/L to repaint your menu at any time.</p>

<p>At any time, you may press ? to see a help file of commands available.</p>
 <h2>BOOKMARKS</h2>
<p>Bookmarks allow users to create their own personallized menus from those available on the variety of Gopher servers available worldwide. The following list of keystrokes aids in developing and maintaining the bookmarks.</p>

<dl> 
 
<dd>a : Add current item to the bookmark list. <br/> A : Add current directory/search to bookmark list. <br/> v : View bookmark list. <br/> d : Delete a bookmark/directory entry.  </dd>
</dl> <h2>MOVING AROUND</h2>
<p>Use the arrow keys to move around.</p>

<dl> 
 
<dd>Use the Arrow Keys to move around. <p> <br/> Up, k ...............: Move to previous line. <br/> Down, j .............: Move to next line. <br/> Right, Return .......: &quot;Enter&quot;/Display current item. <br/> Left, u ............: &quot;Exit&quot; current item/Go up a level.</p> <p> <br/> &gt;, +, Pgdwn, space ..: View next page. <br/> &lt;, -, Pgup, b .......: View previous page.</p> <p> <br/> 0-9 .................: Go to a specific line. <br/> m .................: Go back to the main menu.</p>  </dd>
</dl> <h2>OTHER COMMANDS</h2>
<dl> 
 
<dd>s : Save current item to a file. <br/> S : Save current list of items to a file. <br/> D : Download a file. <br/> q : Quit with prompt. <br/> Q : Quit unconditionally (also Control/Z). <br/> r : goto root menu of current item. <br/> R : goto root menu of current menu. <br/> = : Display Technical information about current item. <br/> ^ : Display technical information about current directory. <br/> o : Open a new gopher server <br/> w : Open a new gopher server or item by URL <br/> O : Change options. <br/> f : Connect to an anonymous FTP host <br/> / : Search for an item in the menu. <br/> g : &quot;Gripe&quot; via email to administrator of current item. <br/> n : Find next search item. <br/> $, ! : Spawn to subprocess (use &quot;logout&quot; to return to session) <br/> Ctrl-T : Show host's local date and time.  </dd>
</dl> <h2>GOPHER OBJECTS</h2>
<p>Menu entries ending with &quot;/&quot; are directories; additional characteristics for files (such as binary, sound, image, and others) are identified within angle brackets.</p>

<dl> 
 
<dd>Item tag Type Description <br/> -------------------------------------------- <br/> (none) 0 file <br/> / 1 directory <br/> &lt;) s sound file <br/> &lt;Picture&gt; I,g image file <br/> &lt;Movie&gt; ; movie file <br/> &lt;HQX&gt; 4 BinHexed Macintosh file <br/> &lt;Bin&gt; 9 binary file <br/> &lt;PC Bin&gt; 5 DOS binary file <br/> &lt;CSO&gt; 2 CSO (ph/qi) phone-book server <br/> &lt;TEL&gt; 8 telnet connection <br/> &lt;3270&gt; T telnet connection (IBM 3270 emulation) <br/> &lt;MIME&gt; M Multi-purpose Internet Mail Extensions file <br/> &lt;HTML&gt; h HyperText Markup Language file <br/> &lt;?&gt; 7 index-search item <br/> &lt;??&gt; (none) ASK form  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gopher gopher.tc.umn.edu</dt> 
<dd>Connect to the gopher server running on the computer <i>gopher.tc.umn.edu</i>  </dd> 
<dt>gopher -p &quot;1/Information About Gopher&quot; gopher.tc.umn.edu 70</dt> 
<dd>Connect to the gopher server running on port 70 of the computer <i>gopher.tc.umn.edu</i> and start at the menu retrieved with the selector string <i>1/Information About Gopher</i>  </dd> 
<dt>gopher -p 7/indexes/Gopher-index/index -T 7 -i FAQ mudhoney.micro.umn.edu</dt> 
<dd>Connect to the gopher server running on the computer <i>mudhoney.micro.umn.edu</i> and start at the menu of items matching the string <i>FAQ</i> in the index specified by the selector string <i>7/indexes/Gopher-index/index</i>  </dd>
</dl> <h2>CONFIGURATION FILE FORMAT</h2>
<p>The client gets configuration data from the system gopher.rc file and the user's .gopherrc files. The options in these files may be set by using the <b>O</b> key in the client.</p>

<p>See the manual page for gopherrc for more information about these options.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>The client also checks for environment variables for its configuration information. The following variables can be used:</p>
<dl> 
<dt>GOPHER_TELNET:</dt> 
<dd>The program used to connect to telnet services</dd> 
<dt>GOPHER_TN3270:</dt> 
<dd>The program used to connect to TN3270 services</dd> 
<dt>GOPHER_HTML:</dt> 
<dd>The program used to read HyperText Markup Language documents.</dd> 
<dt>GOPHER_PRINTER:</dt> 
<dd>The program used to print from a pipe.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$HOME/.gopherrc</dt> 
<dd>user bookmarks and configuration information</dd> 
<dt>/usr/local/lib/gopher.rc</dt> 
<dd>system default configuration information (default location - may be somewhere else on your system)</dd> 
<dt>/usr/local/lib/gopher.hlp</dt> 
<dd>client help file displayed by the '?' command (default location - may be somewhere else on your system)  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Internet Gopher(tm) software and documentation is copyright (c) 1991, 1992, 1993, 1994 by the University of Minnesota. Gopher has limitations on its use and comes without a warranty. Please refer to the file 'Copyright' included in the distribution.</p>
