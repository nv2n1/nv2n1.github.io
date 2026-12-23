---

title: "iceauth(1)"
name: "iceauth"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iceauth/"
description: "iceauth – ICE authority file utility"
---

<p>iceauth – ICE authority file utility</p> <h2>SYNOPSIS</h2>
<pre><code>iceauth [ -f authfile ] [ -vqibuV ] [
    command arg ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>iceauth</i> program is used to edit and display the authorization information used in connecting with ICE. This program is usually used to extract authorization records from one machine and merge them in on another (as is the case when using remote logins or granting access to other users). Commands (described below) may be entered interactively, on the <i>iceauth</i> command line, or in scripts.</p> <h2>OPTIONS</h2>
<p><b>-f</b> <i>authfile</i> Name of the authority file to use. Will default to <br/> the file currently in use by the session.</p>
<p><b>-v</b> Turns on extra messages (verbose mode)</p>
<p><b>-q</b> Turns off extra messages (quiet mode)</p>
<p><b>-i</b> Ignore the locks on the authority file</p>
<p><b>-b</b> Break the locks on the authority file</p>
<p><b>-u</b> Print basic usage instructions</p>
<p><b>-V</b> Print version and exit</p> <h2>USAGE</h2>
<p>When <i>iceauth</i> is run it will allow the following set of commands to be entered interactively or in scripts.</p>
<p><b>?</b></p>
<p>List available commands.</p>
<p><b>help</b></p>
<p>Print help information. You may supply a command name to <i>help</i> to get specific information about it.</p>
<p><b>info</b></p>
<p>Print information about the entries in the authority file.</p>
<p><b>list</b></p>
<p>List (print) entries in the authority file. You may specify optional modifiers as below to specify which entries are listed.</p>
<p><i>list</i> [ <i>protocol_name</i> ] [ <i>protocol_data</i> ] [ <i>netid</i> ] [ <i>authname</i> ]</p>
<p><b>add</b></p>
<p>Add an entry to the authority file. This must be in the format</p>
<p><i>add</i> <i>protocol_name</i> <i>protocol_data</i> <i>netid</i> <i>authname</i> <i>authdata</i></p>
<p><b>remove</b></p>
<p>Remove entries from the authority file.</p>
<p><i>remove</i> [ <i>protocol_name</i> ] [ <i>protocol_data</i> ] [ <i>netid</i> ] [ <i>authname</i> ]</p>
<p><b>extract</b></p>
<p>Extract entries from the authority file in to a destination file. You must supply the path to the destination to this command as in the following format. Optional specifiers allow you to narrow which entries are extracted.</p>
<p><i>extract</i> <i>filename</i> [ <i>protocol_name</i> ] [ <i>protocol_data</i> ] [ <i>netid</i> ] [ <i>authname</i> ]</p>
<p><b>merge</b></p>
<p>Merge entries from other files in to the authority file selected by the program. You may supply any number of file paths to this command as follows:</p>
<p><i>merge</i> <i>filename1</i> [ <i>filename2</i> ] [ <i>filename3</i> ] ...</p>
<p><b>exit</b></p>
<p>Save changes and exit the program.</p>
<p><b>quit</b></p>
<p>Abort changes and exit the program without saving.</p>
<p><b>source</b></p>
<p>Read and execute commands from a file.</p>
<p><i>source</i> <i>filename</i></p> <h2>AUTHOR</h2>
<p>Ralph Mor, X Consortium</p>
