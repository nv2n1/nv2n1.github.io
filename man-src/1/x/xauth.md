---

title: "xauth(1)"
name: "xauth"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xauth/"
description: "xauth – X authority file utility"
---

<p>xauth – X authority file utility</p> <h2>SYNOPSIS</h2>
<pre><code>xauth [ -f authfile ] [ -vqibn ] [
    command arg ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xauth</i> program is used to edit and display the authorization information used in connecting to the X server. This program is usually used to extract authorization records from one machine and merge them in on another (as is the case when using remote logins or granting access to other users). Commands (described below) may be entered interactively, on the <i>xauth</i> command line, or in scripts. Note that this program does <b>not</b> contact the X server except when the generate command is used. Normally <i>xauth</i> is not used to create the authority file entry in the first place; the program that starts the X server (often <i>xdm</i> or <i>startx</i>) does that.</p> <h2>OPTIONS</h2>
<p>The following options may be used with <i>xauth</i>. They may be given individually (e.g., <i>-q -i</i>) or may combined (e.g., <i>-qi</i>).</p>
<dl> 
<dt><b>-f <i>authfile</i></b></dt> 
<dd>This option specifies the name of the authority file to use. By default, <i>xauth</i> will use the file specified by the XAUTHORITY environment variable or <i>.Xauthority</i> in the user's home directory.</dd> 
<dt><b>-q</b></dt> 
<dd>This option indicates that <i>xauth</i> should operate quietly and not print unsolicited status messages. This is the default if an <i>xauth</i> command is given on the command line or if the standard output is not directed to a terminal.</dd> 
<dt><b>-v</b></dt> 
<dd>This option indicates that <i>xauth</i> should operate verbosely and print status messages indicating the results of various operations (e.g., how many records have been read in or written out). This is the default if <i>xauth</i> is reading commands from its standard input and its standard output is directed to a terminal.</dd> 
<dt><b>-i</b></dt> 
<dd>This option indicates that <i>xauth</i> should ignore any authority file locks. Normally, <i>xauth</i> will refuse to read or edit any authority files that have been locked by other programs (usually <i>xdm</i> or another <i>xauth</i>).</dd> 
<dt><b>-b</b></dt> 
<dd>This option indicates that <i>xauth</i> should attempt to break any authority file locks before proceeding. Use this option only to clean up stale locks.</dd> 
<dt><b>-n</b></dt> 
<dd>This option indicates that <i>xauth</i> should not attempt to resolve any hostnames, but should simply always print the host address as stored in the authority file.</dd> 
<dt><b>-V</b></dt> 
<dd>This option shows the version number of the xauth executable.</dd>
</dl> <h2>COMMANDS</h2>
<p>The following commands may be used to manipulate authority files:</p>
<dl> 
<dt><b>add <i>displayname protocolname hexkey</i></b></dt> 
<dd>An authorization entry for the indicated display using the given protocol and key data is added to the authorization file. The data is specified as an even-lengthed string of hexadecimal digits, each pair representing one octet. The first digit of each pair gives the most significant 4 bits of the octet, and the second digit of the pair gives the least significant 4 bits. For example, a 32 character hexkey would represent a 128-bit value. A protocol name consisting of just a single period is treated as an abbreviation for <i>MIT-MAGIC-COOKIE-1</i>.  </dd> 
<dt><b>generate <i>displayname protocolname</i> [trusted|untrusted]</b></dt> 
<dd><b>[timeout <i>seconds</i>] [group <i>group-id</i>] [<b>data </b><i>hexdata</i>]</b> <p>This command is similar to add. The main difference is that instead of requiring the user to supply the key data, it connects to the server specified in <i>displayname</i> and uses the SECURITY extension in order to get the key data to store in the authorization file. If the server cannot be contacted or if it does not support the SECURITY extension, the command fails. Otherwise, an authorization entry for the indicated display using the given protocol is added to the authorization file. A protocol name consisting of just a single period is treated as an abbreviation for <i>MIT-MAGIC-COOKIE-1</i>.</p> <p>If the <b>trusted</b> option is used, clients that connect using this authorization will have full run of the display, as usual. If <b>untrusted</b> is used, clients that connect using this authorization will be considered untrusted and prevented from stealing or tampering with data belonging to trusted clients. See the SECURITY extension specification for full details on the restrictions imposed on untrusted clients. The default is <b>untrusted</b>.</p> <p>The <b>timeout</b> option specifies how long in seconds this authorization will be valid. If the authorization remains unused (no clients are connected with it) for longer than this time period, the server purges the authorization, and future attempts to connect using it will fail. Note that the purging done by the server does <b>not</b> delete the authorization entry from the authorization file. The default timeout is 60 seconds.</p> <p>The <b>group</b> option specifies the application group that clients connecting with this authorization should belong to. See the application group extension specification for more details. The default is to not belong to an application group.</p> <p>The <b>data</b> option specifies data that the server should use to generate the authorization. Note that this is <b>not</b> the same data that gets written to the authorization file. The interpretation of this data depends on the authorization protocol. The <i>hexdata</i> is in the same format as the <i>hexkey</i> described in the add command. The default is to send no data.</p>  </dd> 
<dt><b>[n]extract <i>filename displayname...</i></b></dt> 
<dd>Authorization entries for each of the specified displays are written to the indicated file. If the <i>nextract</i> command is used, the entries are written in a numeric format suitable for non-binary transmission (such as secure electronic mail). The extracted entries can be read back in using the <i>merge</i> and <i>nmerge</i> commands. If the filename consists of just a single dash, the entries will be written to the standard output.</dd> 
<dt><b>[n]list [<i>displayname</i>...]</b></dt> 
<dd>Authorization entries for each of the specified displays (or all if no displays are named) are printed on the standard output. If the <i>nlist</i> command is used, entries will be shown in the numeric format used by the <i>nextract</i> command; otherwise, they are shown in a textual format. Key data is always displayed in the hexadecimal format given in the description of the <i>add</i> command.</dd> 
<dt><b>[n]merge [<i>filename</i>...]</b></dt> 
<dd>Authorization entries are read from the specified files and are merged into the authorization database, superseding any matching existing entries. If the <i>nmerge</i> command is used, the numeric format given in the description of the <i>extract</i> command is used. If a filename consists of just a single dash, the standard input will be read if it hasn't been read before.</dd> 
<dt><b>remove <i>displayname</i>...</b></dt> 
<dd>Authorization entries matching the specified displays are removed from the authority file.</dd> 
<dt><b>source <i>filename</i></b></dt> 
<dd>The specified file is treated as a script containing <i>xauth</i> commands to execute. Blank lines and lines beginning with a sharp sign (#) are ignored. A single dash may be used to indicate the standard input, if it hasn't already been read.</dd> 
<dt><b>info</b></dt> 
<dd>Information describing the authorization file, whether or not any changes have been made, and from where <i>xauth</i> commands are being read is printed on the standard output.</dd> 
<dt><b>exit</b></dt> 
<dd>If any modifications have been made, the authority file is written out (if allowed), and the program exits. An end of file is treated as an implicit <i>exit</i> command.</dd> 
<dt><b>quit</b></dt> 
<dd>The program exits, ignoring any modifications. This may also be accomplished by pressing the interrupt character.</dd> 
<dt><b>version</b></dt> 
<dd>This command shows the version number of the xauth executable.</dd> 
<dt><b>help [<i>string</i>]</b></dt> 
<dd>A description of all commands that begin with the given string (or all commands if no string is given) is printed on the standard output.</dd> 
<dt><b>?</b></dt> 
<dd>A short list of the valid commands is printed on the standard output.</dd>
</dl> <h2>DISPLAY NAMES</h2>
<p>Display names for the <i>add</i>, <i>[n]extract</i>, <i>[n]list</i>, <i>[n]merge</i>, and <i>remove</i> commands use the same format as the DISPLAY environment variable and the common <i>-display</i> command line argument. Display-specific information (such as the screen number) is unnecessary and will be ignored. Same-machine connections (such as local-host sockets, shared memory, and the Internet Protocol hostname <i>localhost</i>) are referred to as <i>hostname</i>/unix:<i>displaynumber</i> so that local entries for different machines may be stored in one authority file.</p> <h2>EXAMPLE</h2>
<p>The most common use for <i>xauth</i> is to extract the entry for the current display, copy it to another machine, and merge it into the user's authority file on the remote machine:</p>

<pre>        %  xauth extract - $DISPLAY | ssh otherhost xauth merge -</pre>
<p>The following command contacts the server :0 to create an authorization using the MIT-MAGIC-COOKIE-1 protocol. Clients that connect with this authorization will be untrusted.</p>
<pre>	%  xauth generate :0 .</pre> <h2>ENVIRONMENT</h2>
<p>This <i>xauth</i> program uses the following environment variables:</p>
<dl> 
<dt><b>XAUTHORITY</b></dt> 
<dd>to get the name of the authority file to use if the <i>-f</i> option isn't used.</dd> 
<dt><b>HOME</b></dt> 
<dd>to get the user's home directory if XAUTHORITY isn't defined.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.Xauthority</i></dt> 
<dd>default authority file if XAUTHORITY isn't defined.</dd>
</dl> <h2>SEE ALSO</h2>
<p>X(7), <a href="/docs/linux/man/7-xsecurity/">Xsecurity</a>(7), <a href="/docs/linux/man/1-xhost/">xhost</a>(1), <a href="/docs/linux/man/1-xserver/">Xserver</a>(1), <a href="/docs/linux/man/1-xdm/">xdm</a>(1), <a href="/docs/linux/man/1-startx/">startx</a>(1), <a href="/docs/linux/man/3-xau/">Xau</a>(3).</p> <h2>BUGS</h2>
<p>Users that have insecure networks should take care to use encrypted file transfer mechanisms to copy authorization entries between machines. Similarly, the <i>MIT-MAGIC-COOKIE-1</i> protocol is not very useful in insecure environments. Sites that are interested in additional security may need to use encrypted authorization mechanisms such as Kerberos.</p>
<p>Spaces are currently not allowed in the protocol name. Quoting could be added for the truly perverse.</p> <h2>AUTHOR</h2>
<p>Jim Fulton, MIT X Consortium</p>
