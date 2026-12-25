---

title: "htdbm(1)"
name: "htdbm"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htdbm/"
description: "htdbm – Manipulate DBM password databases"
---

<p>htdbm – Manipulate DBM password databases</p>
 <h2>SYNOPSIS</h2>
<p>htdbm [ -TDBTYPE ] [ -i ] [ -c ] [ -m | -B | -d | -s | -p ] [ -C cost ] [ -t ] [ -v ] filename username</p><p>htdbm -b [ -TDBTYPE ] [ -c ] [ -m | -B | -d | -s | -p ] [ -C cost ] [ -t ] [ -v ] filename username password</p><p>htdbm -n [ -i ] [ -c ] [ -m | -B | -d | -s | -p ] [ -C cost ] [ -t ] [ -v ] username</p><p>htdbm -nb [ -c ] [ -m | -B | -d | -s | -p ] [ -C cost ] [ -t ] [ -v ] username password</p><p>htdbm -v [ -TDBTYPE ] [ -i ] [ -c ] [ -m | -B | -d | -s | -p ] [ -C cost ] [ -t ] [ -v ] filename username</p><p>htdbm -vb [ -TDBTYPE ] [ -c ] [ -m | -B | -d | -s | -p ] [ -C cost ] [ -t ] [ -v ] filename username password</p><p>htdbm -x [ -TDBTYPE ] filename username</p><p>htdbm -l [ -TDBTYPE ]</p><h2>SUMMARY</h2>
<p><b>htdbm</b> is used to manipulate the DBM format files used to store usernames and password for basic authentication of HTTP users via mod_authn_dbm. See the <b>dbmmanage</b> documentation for more information about these DBM files.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Use batch mode; <i>i.e.</i>, get the password from the command line rather than prompting for it. This option should be used with extreme care, since <b>the password is clearly visible</b> on the command line. For script use see the <b>-i</b> option.</dd> 
<dt><b>-i</b></dt> 
<dd>Read the password from stdin without verification (for script usage).</dd> 
<dt><b>-c</b></dt> 
<dd>Create the <i>passwdfile</i>. If <i>passwdfile</i> already exists, it is rewritten and truncated. This option cannot be combined with the <b>-n</b> option.</dd> 
<dt><b>-n</b></dt> 
<dd>Display the results on standard output rather than updating a database. This option changes the syntax of the command line, since the <i>passwdfile</i> argument (usually the first one) is omitted. It cannot be combined with the <b>-c</b> option.</dd> 
<dt><b>-m</b></dt> 
<dd>Use MD5 hashing for passwords. On Windows and Netware, this is the default.</dd> 
<dt><b>-B</b></dt> 
<dd>Use bcrypt hashing for passwords. This is currently considered to be very secure.</dd> 
<dt><b>-C</b></dt> 
<dd>This flag is only allowed in combination with <b>-B</b> (bcrypt hashing). It sets the computing time used for the bcrypt algorithm (higher is more secure but slower, default: 5, valid: 4 to 31).</dd> 
<dt><b>-d</b></dt> 
<dd>Use <b>crypt()</b> hashing for passwords. The default on all platforms but Windows and Netware. Though possibly supported by <b>htdbm</b> on all platforms, it is not supported by the <b>httpd</b> server on Windows and Netware. This algorithm is <b>insecure</b> by today's standards.</dd> 
<dt><b>-s</b></dt> 
<dd>Use SHA hashing for passwords. Facilitates migration from/to Netscape servers using the LDAP Directory Interchange Format (ldif). This algorithm is <b>insecure</b> by today's standards.</dd> 
<dt><b>-p</b></dt> 
<dd>Use plaintext passwords. Though <b>htdbm</b> will support creation on all platforms, the <b>httpd</b> daemon will only accept plain text passwords on Windows and Netware.</dd> 
<dt><b>-l</b></dt> 
<dd>Print each of the usernames and comments from the database on stdout.</dd> 
<dt><b>-v</b></dt> 
<dd>Verify the username and password. The program will print a message indicating whether the supplied password is valid. If the password is invalid, the program exits with error code 3.</dd> 
<dt><b>-x</b></dt> 
<dd>Delete user. If the username exists in the specified DBM file, it will be deleted.</dd> 
<dt><b>-t</b></dt> 
<dd>Interpret the final parameter as a comment. When this option is specified, an additional string can be appended to the command line; this string will be stored in the &quot;Comment&quot; field of the database, associated with the specified username.</dd> 
<dt><b></b><i>filename</i></dt> 
<dd>The filename of the DBM format file. Usually without the extension <b>.db</b>, <b>.pag</b>, or <b>.dir</b>. If <b>-c</b> is given, the DBM file is created if it does not already exist, or updated if it does exist.</dd> 
<dt><b></b><i>username</i></dt> 
<dd>The username to create or update in <i>passwdfile</i>. If <i>username</i> does not exist in this file, an entry is added. If it does exist, the password is changed.</dd> 
<dt><b></b><i>password</i></dt> 
<dd>The plaintext password to be hashed and stored in the DBM file. Used only with the <b>-b</b> flag.</dd> 
<dt><b>-T</b><i>DBTYPE</i></dt> 
<dd>Type of DBM file (SDBM, GDBM, DB, or &quot;default&quot;).  </dd>
</dl> <h2>BUGS</h2>
<p>One should be aware that there are a number of different DBM file formats in existence, and with all likelihood, libraries for more than one format may exist on your system. The three primary examples are SDBM, NDBM, GNU GDBM, and Berkeley/Sleepycat DB 2/3/4. Unfortunately, all these libraries use different file formats, and you must make sure that the file format used by <i>filename</i> is the same format that <b>htdbm</b> expects to see. <b>htdbm</b> currently has no way of determining what type of DBM file it is looking at. If used against the wrong format, will simply return nothing, or may create a different DBM file with a different name, or at worst, it may corrupt the DBM file if you were attempting to write to it.</p>

<p>One can usually use the <b>file</b> program supplied with most Unix systems to see what format a DBM file is in.</p>
 <h2>EXIT STATUS</h2>
<p><b>htdbm</b> returns a zero status (&quot;true&quot;) if the username and password have been successfully added or updated in the DBM File. <b>htdbm</b> returns <b>1</b> if it encounters some problem accessing files, <b>2</b> if there was a syntax problem with the command line, <b>3</b> if the password was entered interactively and the verification entry didn't match, <b>4</b> if its operation was interrupted, <b>5</b> if a value is too long (username, filename, password, or final computed record), <b>6</b> if the username contains illegal characters (see the Restrictions section), and <b>7</b> if the file is not a valid DBM password file.</p>
 <h2>EXAMPLES</h2>
<pre>      htdbm /usr/local/etc/apache/.htdbm-users jsmith
    </pre>

<p>Adds or modifies the password for user <b>jsmith</b>. The user is prompted for the password. If executed on a Windows system, the password will be hashed using the modified Apache MD5 algorithm; otherwise, the system's <b>crypt()</b> routine will be used. If the file does not exist, <b>htdbm</b> will do nothing except return an error.</p>

<pre>      htdbm -c /home/doe/public_html/.htdbm jane
    </pre>

<p>Creates a new file and stores a record in it for user <b>jane</b>. The user is prompted for the password. If the file exists and cannot be read, or cannot be written, it is not altered and <b>htdbm</b> will display a message and return an error status.</p>

<pre>      htdbm -mb /usr/web/.htdbm-all jones Pwd4Steve
    </pre>

<p>Encrypts the password from the command line (<b>Pwd4Steve</b>) using the MD5 algorithm, and stores it in the specified file.</p>
 <h2>SECURITY CONSIDERATIONS</h2>
<p>Web password files such as those managed by <b>htdbm</b> should <i>not</i> be within the Web server's URI space -- that is, they should not be fetchable with a browser.</p>

<p>The use of the <b>-b</b> option is discouraged, since when it is used the plaintext password appears on the command line.</p>

<p>When using the <b>crypt()</b> algorithm, note that only the first 8 characters of the password are used to form the password. If the supplied password is longer, the extra characters will be silently discarded.</p>

<p>The SHA hashing option does not use salting: for a given password, there is only one hashed representation. The <b>crypt()</b> and MD5 formats permute the representation by prepending a random salt string, to make dictionary attacks against the passwords more difficult.</p>

<p>The SHA and <b>crypt()</b> formats are insecure by today's standards.</p>
 <h2>RESTRICTIONS</h2>
<p>On the Windows platform, passwords hashed with <b>htdbm</b> are limited to no more than <b>255</b> characters in length. Longer passwords will be truncated to 255 characters.</p>

<p>The MD5 algorithm used by <b>htdbm</b> is specific to the Apache software; passwords hashed using it will not be usable with other Web servers.</p>

<p>Usernames are limited to <b>255</b> bytes and may not include the character <b>:</b>.</p>
 <h2>FILES</h2>
<p>The DBM password file path is specified as an argument on the command line and may be located anywhere on the filesystem.</p>

<dl> 
<dt><i>filename</i></dt> 
<dd>The DBM format file containing usernames and passwords.  </dd>
</dl>
