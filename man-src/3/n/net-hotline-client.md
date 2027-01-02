---
title: "Net::Hotline::Client(3)"
name: "net-hotline-client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-hotline-client/"
description: "Net::Hotline::Client – Perl library for the Hotline internet client"
---

<p>Net::Hotline::Client – Perl library for the Hotline internet client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Hotline::Client;
    $hlc = new Net::Hotline::Client;
    $hlc-&gt;connect("127.0.0.1")
    $hlc-&gt;chat_handler(\&amp;Chat_Handler);
    $hlc-&gt;msg_handler(\&amp;Msg_Handler);
    $hlc-&gt;login(Login    =&gt; "Steve",
                Password =&gt; "xyzzy",
                Nickname =&gt; "Jobs",
                Icon     =&gt; 128);
    $hlc-&gt;run();
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Net::Hotline::Client is a class implementing a Hotline internet client in Perl. It was specifically developed to aid in the creation of Hotline &quot;bots,&quot; although it's suitable for most other tasks as well. Hotline is an internet client/server system that's sort of a cross between IRC and a BBS. See http://www.hotlinesw.com/ for more information.</p>
<p>This document assumes you have some knowledge of the Hotline client. If not, I suggest downloading it from the URL above. (It's shareware. Mac and PC versions are available)</p> <h2>CAVEATS</h2>
<p>The Hotline protocol is not public. (An RFC? I wish!) This module got its start with the aid of the C source code from the Unix &quot;hx&quot; Hotline client written by Ryan Nielsen, the beginnings of a Java Hotline bot written by Gary Wong, and many hours spent staring at hexdumps of network data. Some features are still not implemented, the most notable being user administration capabilities. Finally, I'm sure all hell will break loose with the next major revision of Hotline. Such is life.</p> <h2>GETTING STARTED</h2>
<p>Before delving into the nitty-gritty details, it's important to understand the philosophy behind design of this module. If you do not read this section first, you will probably be confused by the rest of the documentation. Take the time now and save yourself headaches later.</p>
<p>Hotline is an event-driven protocol. A Hotline client receives packets each time something interesting occurs on the server--a new user joins, someone says something in chat, someone goes idle, etc. The client receives these packets whether it's ready for them or not. This type of interaction lends itself to an event-loop/callback-routine design, which is how this module was originally implemented. Handler routines are set for the events you're interested in, and then the event loop is started.</p>
<p>In this model, client actions are also treated as events. To retrieve the news, for example, the client calls a function that sends a news request to the server and returns a task ID number. The client then returns to the event loop and watches the incoming packet stream for a packet with the same task ID (it will be either a packet containing the news or a task error packet). In the time between when the news request was sent and the response is received from the server, many other unrelated events can (and probably will) occur.</p>
<p>This system works great for things like bots that want to deal with events in a non-linear fashion, but what about when you want to do things in a more deterministic manner? For example, imagine trying to implement a command line FTP-like Hotline client using the event loop model. Sure, it's possible, but it's not pretty! I found this out the hard way. What's needed are what I'm going to call &quot;blocking tasks.&quot; That is, function calls that don't return until their work is done. In this new model, the news request function would not merely return a task ID number, it would return the news itself (or an error, of course).</p>
<p>To accomplish this, the &quot;blocking task&quot; version of the news retrieval function has to do everything that you'd do in the event loop model: send a request for the news and watch the incoming packet stream for the task results. There's no magic here. Of course, the question of what to do with those &quot;unrelated&quot; packets presents itself. They can't just be ignored because they may be telling the client something important like &quot;you've just been disconnected.&quot; On the other hand, allowing them to invoke handler routines might spin us off into another section of the code indefinitely.</p>
<p>The solution I came up with is to let the user decide. All unrelated events that occur during blocking tasks are subject to the bare minimum processing needed to keep the internal state of the client object consistent (tracking joining and leaving users, disconnect messages, etc.). Going further, handler routines can indeed be called. The behavior is controlled by the client object's attributes.</p>
<p>These two modes of operation are called &quot;event loop mode&quot; and &quot;blocking task mode&quot; in the rest of the documentation. It's important to decide which model suits your particular needs before starting your Hotline client code. Blindly mixing and matching these techniques will get you nowhere fast. Now, on to the good stuff...</p> <h2>METHODS</h2> <h3>CONNECTING</h3>
<dl> 
<dt>connect ADDRESS</dt> 
<dd>Opens a network connection to ADDRESS, which can be an IP address or hostname optionally followed by a space or a colon and a port number. If no port is given, it defaults to 5500 (Hotline standard port) <p>Examples:</p>  <pre>    $hlc-&gt;connect(&quot;127.0.0.1:1234&quot;);
    $hlc-&gt;connect(&quot;hostname.com 5678&quot;);
    </pre> <p>Returns 1 if successful, undef otherwise.</p> </dd> 
<dt>disconnect</dt> 
<dd>Closes the network connection. Returns 1 if a connection was closed, undef if the connection wasn't open to begin with.</dd> 
<dt>login PARAMETERS</dt> 
<dd>Logs into a Hotline server opened via &quot;connect()&quot;, and requests the news and the userlist (unless overridden by the &quot;NoNews&quot; and &quot;NoUserList&quot; parameters). Arguments are in a &quot;named parameter&quot; format, and are case-sensitive. The parameters are:  <pre>    Nickname    Your nickname (default: guest)
    Login       Your account name (default: guest)
    Password    Your account password (default: &lt;none&gt;)
    Icon        Your icon number (default: 410, the big red &quot;H&quot;)
    NoNews      If true, do not request the news.
    NoUserList  If true, do not request the userlist.
    </pre> <p>Example of use:</p>  <pre>    $hlc-&gt;login(Login    =&gt; &quot;Steve&quot;,
                Password =&gt; &quot;xyzzy&quot;,
                Nickname =&gt; &quot;Jobs&quot;,
                Icon     =&gt; 128,
                NoNews   =&gt; 1);
    </pre> <p>If omitted, all parameters except Password will default to some sane (if not necessarily &quot;sensible&quot;) value. The news and userlist will be requested unless NoNews and/or NoUserList are explicitly set by the user. Keep in mind that client functions like the tracking of connected users will not work properly without the userlist.</p> <p>In blocking task mode, <b>login()</b> returns 1 on success, undef if an error occurred, and &quot;zero but true&quot; (&quot;0E-0&quot;) if the login was successful, but the news and/or userlist retrieval failed.</p> <p>In event loop mode, <b>login()</b> returns the task number if the login request was sent successfully, undef otherwise.</p> </dd> 
<dt>run</dt> 
<dd>Starts the event loop. Returns when the connection has to the server has been closed.</dd>
</dl> <h3>SETTINGS</h3>
<dl> 
<dt>blocking EXPR</dt> 
<dd>Turns blocking network i/o on or off depending on how EXPR evaluates (true turns blocking i/o on). Returns the current setting. Blocking i/o is on by default. In this mode, the event loop will cycle each time data of any kind comes from the server. This means that your hotline client may spend a lot of its time blocked (and therefore unable to do anything interesting) waiting for something to happen on the server. Using non-blocking i/o will cycle through the event loop more frequently (see &quot;event_timing()&quot; below) regardless of server activity.</dd> 
<dt>blocking_tasks EXPR</dt> 
<dd>With no arguments, returns the blocking task status. With one argument, blocking tasks will be turned on or off depending on how EXPR evaluates (true means blocking task mode is active). Blocking tasks are off by default.</dd> 
<dt>clear_error</dt> 
<dd>Clears the error message text available via &quot;last_error()&quot;. &quot;last_error()&quot; is not cleared by the client object, so you may need to explicitly clear it before running a blocking task to prevent it from containing an old, unrelated error message if the blocking task somehow failed without setting &quot;last_error()&quot;. (This should not happen, but you never know...)</dd> 
<dt>connect_timeout SECS</dt> 
<dd>Sets the connection timeout to SECS seconds (if present). Returns the current connection timeout.</dd> 
<dt>data_fork_extension TEXT</dt> 
<dd>Sets the data fork filename extension for downloads to TEXT (if present). Returns the current data fork filename extension. The default setting is &quot;.data&quot;</dd> 
<dt>downloads_dir PATH</dt> 
<dd>Sets the directory where downloaded files are placed to PATH (if present). Returns the current setting.</dd> 
<dt>event_timing SECS</dt> 
<dd>Sets the event loop timing to SECS seconds (if present). Fractional seconds are allowed. The default setting is 1 second. This option only has an effect when non-blocking i/o is active (see &quot;blocking()&quot;). Returns the current event timing setting.</dd> 
<dt>handlers_during_blocking_tasks EXPR</dt> 
<dd>Allows handlers to run during blocking tasks if EXPR is present and evaluates to true. Returns the current setting. The default setting is off.</dd> 
<dt>path_separator CHARACTER</dt> 
<dd>Sets the path separator to CHARACTER (if present). The default setting is the Mac OS path separator &quot;:&quot;. Returns the current value of the path separator. Note that this is the path separator used when sending commands to the server and has no bearing on what the path separator is on the local system. You should not need to change this, since all current Hotline servers use &quot;:&quot; regardless of the platform they're running on.</dd> 
<dt>rsrc_fork_extension TEXT</dt> 
<dd>Sets the resource fork filename extension for downloads to TEXT (if present). Returns the current resource fork filename extension. The default setting is &quot;.rsrc&quot;</dd> 
<dt>tracker ADDR</dt> 
<dd>Sets the tracker address to ADDR (if present), where ADDR is an IP address or hostname, optionally followed by a colon and a port number. Returns the current tracker address.</dd> 
<dt>xfer_bufsize BYTES</dt> 
<dd>Sets the file transfer buffer size to BYTES. Returns the current buffer size. The default is 4096 bytes.</dd>
</dl> <h3>COMMANDS</h3>
<p>Unless otherwise specified, the methods in this section are treated as &quot;tasks&quot; by Hotline. Their status (start time, finish time, error state, etc.) is tracked internally by task number. In event mode, they return a task number if the request was sent successfully, and undef or an empty list if an error occurred. In blocking task mode, the return values vary.</p>
<p>Some commands (like &quot;chat()&quot; and &quot;pchat()&quot;, for example) are not treated as &quot;tasks&quot; by Hotline. They always return 1 on success, rather than a task number. The actual completion of a such commands can only be determined by examining the resulting data from the server. For example, if you &quot;chat(&quot;hello&quot;)&quot;, you can look for that line of chat in your chat handler. (This is rarely necessary since the failure of such a command usually means that you have much bigger problems.)</p>
<dl> 
<dt>ban USER</dt> 
 
<dt>ban SOCKET</dt> 
<dd>Bans the user specified by a Net::Hotline::User object or a user socket number. <p>In blocking task mode, returns 1 on success or undef if an error occurred. In event loop mode, returns a task number if the request was sent successfully, or undef if an error occurred.</p> </dd> 
<dt>chat LIST</dt> 
<dd>Sends the text formed by the concatenation of LIST to the server as &quot;chat.&quot; Perl newlines (&quot;\n&quot;) are translated to Net::Hotline::Constants::HTLC_NEWLINE, which is Hotline's native newline character. <p>Not treated as a task: returns 1 on success, undef or an empty list on failure.</p> </dd> 
<dt>chat_action LIST</dt> 
<dd>Sends the text formed by the concatenation of LIST to the server as a &quot;chat action.&quot; Perl newlines (&quot;\n&quot;) are translated to Net::Hotline::Constants::HTLC_NEWLINE, which is Hotline's native newline character. <p>Not treated as a task: returns 1 on success, undef or an empty list on failure.</p> </dd> 
<dt>comment PATH, TEXT</dt> 
<dd>Sets the comments for the file or folder located at PATH to TEXT. If TEXT is undef or an empty string, the comments for the file or folder will be removed. <p>In blocking task mode, returns 1 on success or undef if an error occurred. In event loop mode, returns a task number if the request was sent successfully, or undef if an error occurred.</p> </dd> 
<dt>delete_file PATH</dt> 
<dd>Deletes the file or folder located at located at PATH. <p>In blocking task mode, returns 1 on success or undef if an error occurred. In event loop mode, returns a task number if the request was sent successfully, or undef if an error occurred.</p> </dd> 
<dt>get_file PATH</dt> 
<dd>Download the file on the server located at PATH to the local directory set via &quot;downloads_dir()&quot;. In Mac OS, file names longer than 31 characters are truncated, preserving the filename extension (i.e. &quot;.jpg&quot;) if possible. <p>In blocking task mode, returns either an array (in array context) or a reference to an array (in scalar context) containing a Net::Hotline::Task object, a download reference number, and the size of the download on success, an undef or an empty list if an error occurred. Those return values are meant to be fed to &quot;recv_file()&quot; like this (error handling omitted):</p>  <pre>        ($task, $ref, $size) = $hlc-&gt;get_file(&quot;Folder1:file.sit&quot;);
        $hlc-&gt;recv_file($task, $ref, $size);
    </pre> <p>In event loop mode, returns a task number if the request was sent successfully, and undef or an empty list if an error occurred.</p> </dd> 
<dt>get_file_resume PATH</dt> 
<dd>Resume downloading the file on the server located at PATH to the local directory set via &quot;downloads_dir()&quot;. The partially downloaded file(s) must exist in the local download directory, and (on non-Mac OS systems) must have filename extensions matching the current settings of &quot;data_fork_extension()&quot; and &quot;rsrc_fork_extensions()&quot;. <p>In blocking task mode, returns either an array (in array context) or a reference to an array (in scalar context) containing a Net::Hotline::Task object, a download reference number, and the size of the download on success, and undef or an empty list if an error occurred. Those return values are meant to be fed to &quot;recv_file()&quot; like this (error handling omitted):</p>  <pre>        ($task, $ref, $size) = $hlc-&gt;get_file_resume(&quot;Folder1:file.sit&quot;);
        $hlc-&gt;recv_file($task, $ref, $size);
    </pre> <p>In event loop mode, returns a task number if the request was sent successfully, and undef or an empty list if an error occurred.</p> </dd> 
<dt>get_fileinfo PATH</dt> 
<dd>Returns a Net::Hotline::FileInfoItem object corresponding to the file specified by PATH, or undef if an error occurred. Should only be used in blocking task mode.</dd> 
<dt>get_filelist PATH</dt> 
<dd>Returns an array (in array context) or a reference to an array (in scalar context) of Net::Hotline::FileListItem objects corresponding to the contents of the server directory PATH, and the scalar value 0 if an error occurred (in order to distinguish between an empty directory and an error: an empty directory will return an empty list in array context and undef in scalar context). Should only be used in blocking task mode.</dd> 
<dt>get_news</dt> 
<dd>Get the news from the server. <p>Returns an array containing the new posts (in array context) or the news as a string (in scalar context) on success, and undef if an error occurred. Note that successful retrieval of an empty news file will return an empty string (&quot;&quot;) or an empty list. Should only be used in blocking task mode.</p> </dd> 
<dt>get_userinfo SOCKET</dt> 
<dd>Returns information about the user specified by SOCKET as a string, or undef if there was an error. Will not work unless the userlist has been retrieved from the server. Should only be used in blocking task mode.</dd> 
<dt>get_userlist</dt> 
<dd>Returns a reference to a hash keyed by socket number containing Net::Hotline::User objects for all users currently logged on. Should only be used in blocking task mode.</dd> 
<dt>icon ICON</dt> 
<dd>Sets your icon in the userlist to ICON, where ICON is an icon ID number.</dd> 
<dt>kick USER</dt> 
 
<dt>kick SOCKET</dt> 
<dd>Disconnects the user specified by a Net::Hotline::User object or a user socket number. <p>In blocking task mode, returns 1 on success or undef if an error occurred. In event loop mode, returns a task number if the request was sent successfully, or undef if an error occurred.</p> </dd> 
<dt>macbinary MACBIN_FILE, DATA_FILE, DATA_LEN, RSRC_FILE, RSRC_LEN BUF_SIZE, TYPE, CREATOR, COMMENTS, CREATED, MODIFIED, FINDER_FLAGS</dt> 
<dd>Creates a MacBinary II file at the path designated by MACBIN_FILE based on the file paths and other information supplied as arguments (see the &quot;recv_file()&quot; method for a description of the other arguments). If MACBIN_FILE is undefined, it defaults to DATA_FILE with &quot;.bin&quot; tacked onto the end. It returns 1 on success, and undef if MACBIN_FILE already exists or can't be created, if DATA_LEN is greater than zero and DATA_FILE can't be opened, or if RSRC_LEN is greater than zero and RSRC_FILE can't be opened. The error condition is available via both &quot;last_error()&quot; and $! because <b>macbinary()</b> can be called as a method or as a function. Example:  <pre>    # As a method
    unless($hlc-&gt;macbinary(@args))
    {
      die &quot;macbinary: &quot;, $hlc-&gt;last_error();
    }
    # As a function
    unless(macbinary(@args))
    {
      die &quot;macbinary: $!&quot;;
    }
    </pre> </dd> 
<dt>move SRC, DEST</dt> 
<dd>Moves the file or folder located at the path SRC to the directory located at the path DEST. SRC should be the full path to the file or folder you want to move, and DEST should be the full path to the <b>directory</b> you want to move SRC too. The file or folder name should only appear in the SRC path, never in the DEST path. As a consequence, renaming files or folders must be done through &quot;rename()&quot; and cannot be rolled into a &quot;move()&quot; call. Here's an example of a valid call to &quot;move()&quot;:  <pre>    $hlc-&gt;move(&quot;Folder1:file1&quot;, &quot;Folder2:&quot;);
    </pre> <p>This moves the &quot;file1&quot; from &quot;Folder1&quot; to &quot;Folder2&quot;</p> <p>In blocking task mode, returns 1 on success or undef if an error occurred. In event loop mode, returns a task number if the request was sent successfully, or undef if an error occurred.</p> </dd> 
<dt>msg USER, LIST</dt> 
 
<dt>msg SOCKET, LIST</dt> 
<dd>Sends the text formed by the concatenation of LIST as a private message to the user specified by a Net::Hotline::User object or a user socket number. <p>In blocking task mode, returns 1 on success or undef if an error occurred. In event loop mode, returns a task number if the request was sent successfully, or undef if an error occurred.</p> </dd> 
<dt>new_folder PATH</dt> 
<dd>Create a new folder located at PATH. <p>In blocking task mode, returns 1 on success or undef if an error occurred. In event loop mode, returns a task number if the request was sent successfully, or undef if an error occurred.</p> </dd> 
<dt>nick TEXT</dt> 
<dd>Sets your nickname in the userlist to TEXT.</dd> 
<dt>pchat REF, LIST</dt> 
<dd>Sends the text formed by the concatenation of LIST to the private chat window specified by REF. Perl newlines (&quot;\n&quot;) are translated to Net::Hotline::Constants::HTLC_NEWLINE, which is Hotline's native newline character. <p>Not treated as a task: returns 1 on success, undef or an empty list on failure.</p> </dd> 
<dt>pchat_action REF, LIST</dt> 
<dd>Sends the text formed by the concatenation of LIST to the private chat window specified by REF as a &quot;chat action&quot;. Perl newlines (&quot;\n&quot;) are translated to Net::Hotline::Constants::HTLC_NEWLINE, which is Hotline's native newline character. <p>Not treated as a task: returns 1 on success, undef or an empty list on failure.</p> </dd> 
<dt>pchat_accept REF</dt> 
<dd>Accepts an invitaton to the private chat specified by REF. <p>In blocking task mode, returns 1 on success. In event loop mode, returns a task number if the request was sent successfully. In both modes, it returns undef or an empty list if an error occurred.</p> </dd> 
<dt>pchat_decline REF</dt> 
<dd>Declines an invitaton to the private chat specified by REF. <p>Not treated as a task: returns 1 on success, undef or an empty list on failure.</p> </dd> 
<dt>pchat_invite SOCKET, REF</dt> 
<dd>Invite the user specified by SOCKET to an existing private chat specified by REF, or create a new private chat if REF is not given. There is no &quot;pchat_create()&quot; command. To create a new private chat, you must invite someone. Call &quot;pchat_invite()&quot; with your own socket number and no REF argument to create a new private chat with only yourself in it (you will not have to explicitly accept this invitation). <p>In blocking task mode, returns 1 on success, and undef or an empty list if an error occurred.</p> <p>In event mode, it returns a task number if it had to create a new private chat (i.e. if no REF argument was given) or 1 (if inviting to an existing private chat) on success, and undef or an empty list if an error occurred.</p> </dd> 
<dt>pchat_leave REF</dt> 
<dd>Leave the private chat specified by REF. <p>Not treated as a task: returns 1 on success, undef or an empty list on failure.</p> </dd> 
<dt>pchat_subject REF, TEXT</dt> 
<dd>Sets the subject of the private chat specified by REF to TEXT. <p>Not treated as a task: returns 1 on success, undef or an empty list on failure.</p> </dd> 
<dt>post_news LIST</dt> 
<dd>Sends the text formed by the concatenation of LIST to the server as a news post. <p>In blocking task mode, returns 1 on success. In event loop mode, returns a task number if the request was sent successfully. In both modes, it returns undef or an empty list if an error occurred.</p> </dd> 
<dt>put_file SRC_PATH, DEST_PATH, COMMENT</dt> 
<dd>Upload the file located at SRC_PATH to the server directory DEST_PATH, with the file comments COMMENT. SRC_PATH must be in the native path format of the local system (i.e. using &quot;:&quot; as the path separator on Mac OS, and &quot;/&quot; on most other OSes). DEST_PATH must be in Hotline's native path format (&quot;:&quot; as the path separator). If COMMENT is omitted, the actual Finder comments will be read from the file to be uploaded if running on Mac OS. Otherwise, the comments will be blank. &quot;put_file()&quot; tries to upload a new file. If you are resuming a file upload, you must call &quot;send_file_resume()&quot; instead. <p>In blocking task mode, returns an array (in array context) or a reference to an array (in scalar context) containing a Net::Hotline::Task object, an upload reference number, and the size of the upload, and undef or an empty list if an error occurred. Those return values are meant to be fed to &quot;send_file()&quot; like this (error handling omitted):</p>  <pre>        ($task, $ref, $size) = $hlc-&gt;put_file(&quot;/home/john/file.gz&quot;,
                                              &quot;Folder1:Folder2&quot;
                                              &quot;A fun file!&quot;);
        $hlc-&gt;send_file($task, $ref, $size);
    </pre> <p>In event loop mode, returns a task number if the request was sent successfully, and undef or an empty list if an error occurred.</p> </dd> 
<dt>put_file_resume SRC_PATH, DEST_PATH, COMMENT</dt> 
<dd>Resume uploading the file located at SRC_PATH to the server directory DEST_PATH, with the file comments COMMENT. SRC_PATH must be in the native path format of the local system (i.e. using &quot;:&quot; as the path separator on Mac OS, and &quot;/&quot; on most other OSes). DEST_PATH must be in Hotline's native path format (&quot;:&quot; as the path separator). If COMMENT is omitted, the actual Finder comments will be read from the file to be uploaded if running on Mac OS. Otherwise, the comments will be blank. Use &quot;put_file()&quot; to upload a new file. <p>In blocking task mode, returns an array (in array context) or a reference to an array (in scalar context) containing a Net::Hotline::Task object, an upload reference number, the size of the upload, and additional information needed to resume the upload, and undef or an empty list if an error occurred. Those return values are meant to be fed to &quot;send_file()&quot; like this (error handling omitted):</p>  <pre>        ($task, $ref, $size, $rflt) = 
          $hlc-&gt;put_file_resume(&quot;/home/john/file.gz&quot;,
                                &quot;Folder1:Folder2&quot;
                                &quot;A fun file!&quot;);
        $hlc-&gt;send_file($task, $ref, $size, $rflt);
    </pre> <p>In event loop mode, returns a task number if the request was sent successfully, and undef or an empty list if an error occurred.</p> </dd> 
<dt>recv_file TASK, REF, SIZE</dt> 
<dd>Starts receiving the file designated by the Net::Hotline::Task object TASK, the download reference number REF, and the size in bytes SIZE returned by &quot;get_file()&quot; (in blocking task mode) or supplied to the &quot;get_file()&quot; handler routine (in event loop mode). When the download is complete, &quot;recv_file()&quot; returns a reference to an array containing the following values:  <pre>    DATA_FILE      Path to the file containing the data fork.
    DATA_LEN       Length of the data fork.
    RSRC_FILE      Path to the file containing the Mac resource fork.
    RSRC_LEN       Length of the resource fork.
    BUFSIZE        Buffer size that was used during the download.
    TYPE           Four-letter Mac file type code.
    CREATOR        Four-letter Mac file creator code.
    COMMENTS       Mac Finder comments.
    CREATED        Date created (in Mac time format)
    MODIFIED       Date modified (in Mac time format)
    FINDER_FLAGS   Mac finder flags packed in two bytes.
    </pre> <p>which are typically fed to the &quot;macbinary()&quot; method to create a single MacBinary II file from the separate resource fork and data fork files. (On Mac OS systems, a single Mac OS-native two-forked file is created, so there's no need to call &quot;macbinary()&quot;) Here's an example of typical usage (error checking omitted):</p>  <pre>    # Event loop mode:
    # (Inside your get_file() handler subroutine)
    ...
    $ret = $hlc-&gt;recv_file($task, $ref, $size);
    $hlc-&gt;macbinary(undef, $ret);
    ...
    </pre> <p>or</p>  <pre>    # Blocking task mode:
    ...
    ($task, $ref, $size) = $hlc-&gt;get_file($path);
    $ret = $hlc-&gt;recv_file($task, $ref, $size);
    $hlc-&gt;macbinary(undef, $ret)
    ...
    </pre> <p>See &quot;macbinary()&quot; for more details on its usage. If either the data fork or resource fork is empty, the fork length returned by &quot;recv_file()&quot; will be zero and the file path returned will be undef.</p> </dd> 
<dt>rename PATH, NAME</dt> 
<dd>Renames the file or folder located at PATH to NAME. Note that PATH is the full path to the target, but NAME is just the new name without any path specification. Example:  <pre>    $hlc-&gt;rename(&quot;Pets:cat&quot;, &quot;dog&quot;);
    </pre> <p>This changes the name of the file &quot;cat&quot; in the folder &quot;Pets&quot; to &quot;dog&quot;</p> <p>In blocking task mode, returns 1 on success or undef if an error occurred. In event loop mode, returns a task number if the request was sent successfully, or undef if an error occurred.</p> </dd> 
<dt>send_file TASK, REF, SIZE, RFLT</dt> 
<dd>Starts sending the file designated by the Net::Hotline::Task object TASK, the upload reference number REF, the size in bytes SIZE, and the resume information RFLT returned by &quot;put_file()&quot; (in blocking task mode) or supplied to the &quot;put_file()&quot; handler routine (in event loop mode). Returns 1 if the upload completed successfully, or undef if there was an error.</dd> 
<dt>tracker_list TIMEOUT</dt> 
<dd>Connects to the server set via the &quot;tracker()&quot; method and retrieves the list of servers tracked by that tracker. Returns an array (in array context) or a reference to an array (in scalar context) of Net::Hotline::TrackerListItem objects on success, and undef or an empty list on failure, with the error condition available via &quot;last_error()&quot;. <p>The initial connection to the tracker will timeout after TIMEOUT seconds, or the current value set via &quot;connection_timeout()&quot; if TIMEOUT is omitted. A TIMEOUT value of zero will disable the timeout.</p> <p>Note that this method does not return until it has retrieved the list of tracked servers, and that the timeout applies <b>only</b> to the initial connection to the tracker. It is often the case with overloaded trackers that this method will hang when writing to or reading from the tracker (regardless of the timeout value), many times resulting in a &quot;die&quot; with a broken pipe error in one of the network I/O functions. To avoid this, either try a more responsive tracker and/or wrap your &quot;tracker_list()&quot; call in an &quot;eval&quot; block and check $@.</p> </dd>
</dl> <h3>REQUESTS</h3>
<p>All the methods in this section are treated as &quot;tasks&quot; by Hotline. Their status (start time, finish time, error state, etc.) is tracked internally by task number. They return a task number if the request was sent successfully, undef otherwise.</p>
<p>When a tasks completes, the data is stored in the appropriate Net::Hotline::Client attribute. For example, when a &quot;req_news()&quot; task completes, the data is available via the <b>news()</b> method.</p>
<dl> 
<dt>req_filelist PATH</dt> 
<dd>Requests the file listing for the folder specified by PATH, or the root directory if PATH is omitted.</dd> 
<dt>req_fileinfo PATH</dt> 
<dd>Requests the file information for the file or folder specified by PATH.</dd> 
<dt>req_news</dt> 
<dd>Requests the news from the server.</dd> 
<dt>req_userinfo SOCKET</dt> 
<dd>Requests user information for the user specified by SOCKET.</dd> 
<dt>req_userlist</dt> 
<dd>Request the list of users currently logged on.</dd>
</dl> <h3>ATTRIBUTES</h3>
<p>The methods in this section return data or references to data structures in the Net::Hotline::Client object. Some data structures contain references to objects. For details on those objects, see their respective documentation (i.e. perldoc Net::Hotline::User)</p>
<dl> 
<dt>agreement</dt> 
<dd>Returns a reference to the server's user agreement text, or undef if there is none.</dd> 
<dt>connected</dt> 
<dd>Returns true if a network connection to a server is open.</dd> 
<dt>files</dt> 
<dd>Returns a reference to a hash of arrays containing Net::Hotline::FileListItem objects, keyed by directory path. Here's some sample code that prints the entire file tree:  <pre>    $files = $hlc-&gt;files();              # Get reference to the file tree
    foreach $directory (keys(%{$files}))
    {
      print &quot;$directory\n&quot;;              # Ex: &quot;Uploads:Pictures&quot;
      foreach $file (@{$files-&gt;{$directory}})
      {
        print &quot;\t&quot;, $file-&gt;name(), &quot;\n&quot;; # Ex: &quot;Picture.jpg&quot;
      }
    }
    </pre> </dd> 
<dt>last_activity</dt> 
<dd>Returns the time the last packet was received from the server in the system's native &quot;time()&quot; format. (Usually seconds since the Unix epoch. MacPerl is probably the only odd-ball)</dd> 
<dt>last_error</dt> 
<dd>Returns a text error message detailing the last error that occurred. Use this method to determine the cause of failure when a blocking task returns undef. Example:  <pre>        ...
        $hlc-&gt;blocking_tasks(1);
        ...
        $hlc-&gt;get_filelist(&quot;Folder1&quot;) || die $hlc-&gt;last_error();
    </pre> <p>Don't rely on &quot;last_error()&quot; unless you're in blocking task mode. In event loop mode, set a handler routine via &quot;task_error_handler()&quot; and deal with errors there via the task object's &quot;error()&quot; and &quot;error_text()&quot; methods.</p> </dd> 
<dt>logged_in</dt> 
<dd>Returns true if currently logged into a server.</dd> 
<dt>news</dt> 
<dd>Returns a reference to an array of news posts, or undef if the news has not yet been requested or is empty.</dd> 
<dt>pchats</dt> 
<dd>Returns a reference to a hash of Net::Hotline::PrivateChat objects, keyed by reference number, that represent all the private chats that the client is currently engaged in, or undef or an empty list if not in any private chats.</dd> 
<dt>server</dt> 
<dd>Returns the address of the server currently connected to as a hostname or IP address, depending on what the actual argument to &quot;connect()&quot; was. If the port connected to is anything other than the standard Hotline port (5500), then a colon and the port number are tacked onto the end of the server name. If not connected at all, undef is returned.</dd> 
<dt>userlist</dt> 
<dd>Returns a reference to a hash of Net::Hotline::User objects keyed by socket number, or undef if the userlist has not yet been received.</dd> 
<dt>user_by_nick REGEX</dt> 
<dd>Returns reference(s) to user objects with nicknames matching REGEX, and undef or an empty list if there are no matches. Also returns undef or an empty list if called before the userlist has been retrieved from the server. REGEX is treated as a case-sensitive anchored regular expression internally (i.e. &quot;/^REGEX$/&quot;). If your regex matches more than one user's nickname, and &quot;user_by_nick()&quot; was called in array context, an array of references to user objects will be returned. Otherwise, the first user object that matched will be returned (as ordered by socket number, from low to high).</dd> 
<dt>user_by_socket SOCKET</dt> 
<dd>Returns the user object whose socket number is equal to SOCKET, or undef if there is no user at that socket.</dd>
</dl> <h3>HANDLERS</h3>
<p>The methods in this section deal with getting and setting the handler routines for events and tasks. If you do not set your own handler for an event, the default handler (usually just a print to STDOUT) will be used. You can enable and disable the default handlers with the &quot;default_handlers()&quot; method. They are disabled by default.</p>
<dl> 
<dt>default_handlers EXPR</dt> 
<dd>If EXPR is omitted, it returns the default handler setting. Otherwise, it sets the default handler setting to EXPR (anything that evaluates to true is considered &quot;on&quot;). Default handlers are disabled by default.</dd> 
<dt>handlers</dt> 
<dd>Returns a reference to a hash, keyed by event type strings (the strings in CAPS below). The values associated with the keys are either code references or undef. Event types are as follows:  <pre>    Events:
    AGREEMENT      User agreement text received.
    CHAT           New chat appeared.
    CHAT_ACTION    A new chat &quot;action&quot; appeared.
    COLOR          A user changed color in the userlist.
    EVENT          Next cycle in the event loop.
    ICON           A user changed icon in the userlist.
    JOIN           A user joined the server.
    LEAVE          A user left the server.
    MSG            A private message arrived.
    NEWS           News received.
    NEWS_POSTED    A news post was made by another user.
    NICK           A user changed nickname in the userlist.
    PCHAT_CHAT     New private chat appeared.
    PCHAT_ACTION   A new private chat action appeared.
    PCHAT_INVITE   An invitation to private chat arrived.
    PCHAT_JOIN     A user joined a private chat.
    PCHAT_LEAVE    A user left a private chat.
    PCHAT_SUBJECT  Private chat subject changed.
    QUIT           The server was shutdown politely.
    SERVER_MSG     A server message arrived.
    Tasks:
    BAN            Ban user task completed.
    FILE_DELETE    A file or folder was deleted.
    FILE_GET       A file download is ready to begin.
    FILE_PUT       A file upload is ready to begin.
    FILE_GET_INFO  File information received.
    FILE_SET_INFO  File information set.
    FILE_LIST      File list received.
    FILE_MKDIR     New folder created.
    FILE_MOVE      A file or folder was moved.
    KICK           Disconnect user task completed.
    LOGIN          Login task completed.
    NEWS_POST      News post task completed.
    PCHAT_ACCEPT   You have joined a private chat.
    PCHAT_CREATE   New private chat created.
    SEND_MSG       Private message sent.
    TASK_ERROR     A task error ocurred.
    USER_GETINFO   User information received.
    USER_LIST      User list received.
    </pre> </dd>
</dl> <h3>SET/GET HANDLERS</h3>
<p>The methods in this section expect either one code reference argument, or no arguments at all. With one argument, the handler is set to the given code reference. The return value is always the current value of the handler (should be either undef or a code reference).</p>
<p>The code reference should point to a subroutine that expects at least one argument: the Net::Hotline::Client object itself (listed as &quot;SELF&quot; below). Other arguments vary according to the event being handled. In this section, only the varying arguments to the handler subroutine are described.</p>
<p>Also note that you don't have to do the &quot;obvious&quot; tasks associated with each handler. For example, in the &quot;leave&quot; handler, you don't have to remove the user from the userlist. That will be done for you by the Net::Hotline::Client object.</p>
<p><i>EVENTS</i></p>
<dl> 
<dt>agreement_handler CODE (SELF, TEXT)</dt> 
<dd>User agreement text received.  <pre>    TEXT        Reference to the agreement text.
    </pre> </dd> 
<dt>chat_handler CODE (SELF, TEXT)</dt> 
<dd>New chat appeared.  <pre>    TEXT        Reference to the chat text.
    </pre> </dd> 
<dt>chat_action_handler CODE (SELF, TEXT)</dt> 
<dd>A new chat &quot;action&quot; appeared.  <pre>    TEXT        Reference to the chat action text.
    </pre> </dd> 
<dt>color_handler CODE (SELF, USER, OLD_COLOR, NEW_COLOR)</dt> 
<dd>A user changed color in the userlist.  <pre>    USER        A Net::Hotline::User object.
    OLD_COLOR   The user's previous color.
    NEW_COLOR   The user's new color.
    </pre> <p>Valid colors:</p>  <pre>    1    Black  Active normal user.  
    2    Red    Active admin user.
    3    Gray   Inactive normal user.
    4    Pink   Inactive admin user.
    </pre> <p>The hash %Net::Hotline::Constants::HTLC_COLORS contains color number-to-name mappings.</p> </dd> 
<dt>event_loop_handler CODE (SELF, IDLE)</dt> 
<dd>Next cycle in the event loop. Idle events only occur when non-blocking i/o is active.  <pre>    IDLE        True if the event is an idle event.
    </pre> </dd> 
<dt>icon_handler CODE (SELF, USER, OLD_ICON, NEW_ICON)</dt> 
<dd>A user changed icon in the userlist.  <pre>    USER        A Net::Hotline::User object.
    OLD_ICON    The user's previous icon number.
    NEW_ICON    The user's new icon number.
    </pre> </dd> 
<dt>join_handler CODE (SELF, USER)</dt> 
<dd>A user joined the server.  <pre>    USER        A Net::Hotline::User object.
    </pre> </dd> 
<dt>leave_handler CODE (SELF, USER)</dt> 
<dd>A user left the server.  <pre>    USER        A Net::Hotline::User object.
    </pre> </dd> 
<dt>msg_handler CODE (SELF, USER, TEXT, REPLY-TO)</dt> 
<dd>A private message arrived.  <pre>    USER        Reference to the sender's Net::Hotline::User object.
    TEXT        Reference to the message text.
    REPLY-TO    Reference to the text to which this is a reply (if any)
    </pre> </dd> 
<dt>news_posted_handler CODE (SELF, TEXT)</dt> 
<dd>A news post was made by another user.  <pre>    TEXT        Reference to the news post text.
    </pre> </dd> 
<dt>nick_handler CODE (SELF, USER, OLD_NICK, NEW_NICK)</dt> 
<dd>A user changed nickname in the userlist.  <pre>    USER        A Net::Hotline::User object.
    OLD_NICK    The user's previous nickname.
    NEW_NICK    The user's new nickname.
    </pre> </dd> 
<dt>pchat_action_handler (SELF, REF, TEXT)</dt> 
<dd>A new private chat action appeared.  <pre>    REF         Private chat reference number.
    TEXT        Reference to the chat action text.
    </pre> </dd> 
<dt>pchat_chat_handler (SELF, REF, TEXT)</dt> 
<dd>New private chat appeared.  <pre>    REF         Private chat reference number.
    TEXT        Reference to the chat text.
    </pre> </dd> 
<dt>pchat_invite_handler (SELF, REF, SOCKET, NICK)</dt> 
<dd>An invitation to private chat arrived.  <pre>    REF         Private chat reference number.
    SOCKET      Socket number of the inviting user.
    NICK        Nick of the inviting user.
    </pre> </dd> 
<dt>pchat_join_handler (SELF, PCHAT, SOCKET)</dt> 
<dd>A user joined a private chat.  <pre>    PCHAT       A Net::Hotline::PrivateChat object.
    SOCKET      Socket number of the joining user.
    </pre> </dd> 
<dt>pchat_leave_handler (SELF, PCHAT, SOCKET)</dt> 
<dd>A user left a private chat.  <pre>    PCHAT       A Net::Hotline::PrivateChat object.
    SOCKET      Socket number of the leaving user.
    </pre> <p>Note that the user who left will no longer be in the private chat object's userlist.</p> </dd> 
<dt>pchat_subject_handler (SELF, REF, TEXT)</dt> 
<dd>Private chat subject changed.  <pre>    REF         Private chat reference number.
    TEXT        Reference to the subject text.
    </pre> </dd> 
<dt>quit_handler CODE (SELF, TEXT)</dt> 
<dd>The server was shutdown politely.  <pre>    TEXT        Reference to shutdown message text.
    </pre> </dd> 
<dt>server_msg_handler CODE (SELF, TEXT)</dt> 
<dd>A server message arrived.  <pre>    TEXT        Reference to the message text.
    </pre> </dd>
</dl>
<p><i>TASKS</i></p>
<dl> 
<dt>ban_handler CODE (SELF, TASK)</dt> 
<dd>Ban user task completed.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>delete_file_handler CODE (SELF, TASK)</dt> 
<dd>A file or folder was deleted.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>file_info_handler CODE (SELF, TASK, INFO)</dt> 
<dd>File information received.  <pre>    TASK        A Net::Hotline::Task object.
    INFO        A Net::Hotline::FileInfoItem object.
    </pre> </dd> 
<dt>file_list_handler CODE (SELF, TASK)</dt> 
<dd>File list received.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>get_file_handler CODE (SELF, TASK, REF, SIZE)</dt> 
<dd>A file download is ready to begin.  <pre>    TASK        A Net::Hotline::Task object.
    REF         Download reference number.
    SIZE        Size of download in bytes.
    </pre> <p>If you do not set a handler for &quot;get_file()&quot;, a default handler will be used regardless of your &quot;default_handlers()&quot; setting. The default handler simply does:</p>  <pre>    SELF-&gt;recv_file(TASK, REF, SIZE);
    </pre> <p>which initiates the file download and does not return until the download has completed. If you want to download in the background, call &quot;fork()&quot; (or something similar) in your handler routine.</p> </dd> 
<dt>kick_handler CODE (SELF, TASK)</dt> 
<dd>Disconnect user task completed.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>login_handler CODE (SELF, TASK)</dt> 
<dd>Login task completed.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>move_file CODE (SELF, TASK)</dt> 
<dd>A file or folder was moved.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>new_folder CODE (SELF, TASK)</dt> 
<dd>New folder created.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>news_handler CODE (SELF, TASK)</dt> 
<dd>The news has arrived and is now available via the &quot;news()&quot; method.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>pchat_accept_handler (SELF, TASK, PCHAT)</dt> 
<dd>You have joined a private chat.  <pre>    TASK        A Net::Hotline::Task object.
    PCHAT       A Net::Hotline::PrivateChat object.
    </pre> </dd> 
<dt>pchat_create (SELF, TASK, PCHAT)</dt> 
<dd>New private chat created.  <pre>    TASK        A Net::Hotline::Task object.
    PCHAT       A Net::Hotline::PrivateChat object.
    </pre> <p>Note that you do not have to save the private chat object yourself. The client object keeps track of all private chats it is currently engaged in (the list is accessible via the &quot;pchats()&quot; method), updates the userlists as users join and leave, and deletes the objects when you leave the private chat.</p> </dd> 
<dt>post_news_handler CODE (SELF, TASK)</dt> 
<dd>News post task completed.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>put_file_handler CODE (SELF, TASK, REF, SIZE, RFLT)</dt> 
<dd>A file upload is ready to begin.  <pre>    TASK        A Net::Hotline::Task object.
    REF         Download reference number.
    SIZE        Size of the upload in bytes.
    RFLT        Data needed to resume an upload.
    </pre> <p>If you do not set a handler for &quot;put_file()&quot;, a default handler will be used regardless of your &quot;default_handlers()&quot; setting. The default handler simply does:</p>  <pre>    SELF-&gt;send_file(TASK, REF, SIZE, RFLT);
    </pre> <p>which initiates the file upload and does not return until the upload has completed. If you want to upload in the background, call &quot;fork()&quot; (or something similar) in your handler routine.</p> </dd> 
<dt>send_msg_handler CODE (SELF, TASK)</dt> 
<dd>Private message sent.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>set_file_info_handler CODE (SELF, TASK)</dt> 
<dd>File information set (this includes both renaming and setting file comments).  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>task_error_handler CODE (SELF, TASK)</dt> 
<dd>A task error ocurred.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>user_info_handler CODE (SELF, TASK)</dt> 
<dd>User information received.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd> 
<dt>user_list_handler CODE (SELF, TASK)</dt> 
<dd>User list received.  <pre>    TASK        A Net::Hotline::Task object.
    </pre> </dd>
</dl> <h3>MISCELLANEOUS</h3>
<dl> 
<dt>debug EXPR</dt> 
<dd>If EXPR is omitted, returns the debugging status (off by default), otherwise sets debugging status to EXPR (true means debugging is on).</dd> 
<dt>version</dt> 
<dd>Returns the Net::Hotline::Client version string.</dd>
</dl> <h2>TO DO</h2>
<dl> 
<dt>•</dt> 
<dd>User administration.</dd>
</dl> <h2>BUGS</h2>
<p>Please send bug reports to siracusa@mindspring.com.</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@mindspring.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright(c) 1999 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
