---

title: "keyctl(1)"
name: "keyctl"
section: "1"
letter: "k"
url: "/docs/linux/man/1-keyctl/"
description: "keyctl – key management facility control"
---

<p>keyctl – key management facility control</p> <h2>SYNOPSIS</h2>
<pre><code>keyctl --version
  
  keyctl supports [&lt;cap&gt; | --raw]
  
  keyctl id [&lt;keyring&gt;]
  
  keyctl show [-x] [&lt;keyring&gt;]
  
  keyctl add [-x] &lt;type&gt; &lt;desc&gt; &lt;data&gt; &lt;keyring&gt;
  
  keyctl padd [-x] &lt;type&gt; &lt;desc&gt; &lt;keyring&gt;
  
  keyctl request &lt;type&gt; &lt;desc&gt; [&lt;dest_keyring&gt;]
  
  keyctl request2 &lt;type&gt; &lt;desc&gt; &lt;info&gt;
    [&lt;dest_keyring&gt;]
  
  keyctl prequest2 &lt;type&gt; &lt;desc&gt; [&lt;dest_keyring&gt;]
  
  keyctl update [-x] &lt;key&gt; &lt;data&gt;
  
  keyctl pupdate [-x] &lt;key&gt;
  
  keyctl newring &lt;name&gt; &lt;keyring&gt;
  
  keyctl revoke &lt;key&gt;
  
  keyctl clear &lt;keyring&gt;
  
  keyctl link &lt;key&gt; &lt;keyring&gt;
  
  keyctl unlink &lt;key&gt; [&lt;keyring&gt;]
  
  keyctl move [-f] &lt;key&gt; &lt;from_keyring&gt; &lt;to_keyring&gt;
  
  keyctl search &lt;keyring&gt; &lt;type&gt; &lt;desc&gt;
    [&lt;dest_keyring&gt;]
  
  keyctl restrict_keyring &lt;keyring&gt; [&lt;type&gt;
    [&lt;restriction&gt;]]
  
  keyctl read &lt;key&gt;
  
  keyctl pipe &lt;key&gt;
  
  keyctl print &lt;key&gt;
  
  keyctl list &lt;keyring&gt;
  
  keyctl rlist &lt;keyring&gt;
  
  keyctl describe &lt;keyring&gt;
  
  keyctl rdescribe &lt;keyring&gt; [sep]
  
  keyctl chown &lt;key&gt; &lt;uid&gt;
  
  keyctl chgrp &lt;key&gt; &lt;gid&gt;
  
  keyctl setperm &lt;key&gt; &lt;mask&gt;
  
  keyctl new_session [&lt;name&gt;]
  
  keyctl session
  
  keyctl session - [&lt;prog&gt; &lt;arg1&gt; &lt;arg2&gt; ...]
  
  keyctl session &lt;name&gt; [&lt;prog&gt; &lt;arg1&gt; &lt;arg2&gt;
    ...]
  
  keyctl instantiate [-x] &lt;key&gt; &lt;data&gt; &lt;keyring&gt;
  
  keyctl pinstantiate [-x] &lt;key&gt; &lt;keyring&gt;
  
  keyctl negate &lt;key&gt; &lt;timeout&gt; &lt;keyring&gt;
  
  keyctl reject &lt;key&gt; &lt;timeout&gt; &lt;error&gt; &lt;keyring&gt;
  
  keyctl timeout &lt;key&gt; &lt;timeout&gt;
  
  keyctl security &lt;key&gt;
  
  keyctl reap [-v]
  
  keyctl purge &lt;type&gt;
  
  keyctl purge [-i] [-p] &lt;type&gt; &lt;desc&gt;
  
  keyctl purge -s &lt;type&gt; &lt;desc&gt;
  
  keyctl get_persistent &lt;keyring&gt; [&lt;uid&gt;]
  
  keyctl dh_compute &lt;private&gt; &lt;prime&gt; &lt;base&gt;
  
  keyctl dh_compute_kdf &lt;private&gt; &lt;prime&gt; &lt;base&gt;
    &lt;output_length&gt; &lt;hash_type&gt;
  
  keyctl dh_compute_kdf_oi [-x] &lt;private&gt; &lt;prime&gt;
    &lt;base&gt; &lt;output_length&gt; &lt;hash_type&gt;
  
  keyctl pkey_query &lt;key&gt; &lt;pass&gt; [k=v]*
  
  keyctl pkey_encrypt &lt;key&gt; &lt;pass&gt; &lt;datafile&gt; [k=v]*
    &gt;&lt;encfile&gt;
  
  keyctl pkey_decrypt &lt;key&gt; &lt;pass&gt; &lt;encfile&gt; [k=v]*
    &gt;&lt;datafile&gt;
  
  keyctl pkey_sign &lt;key&gt; &lt;pass&gt; &lt;datafile&gt; [k=v]*
    &gt;&lt;sigfile&gt;
  
  keyctl pkey_decrypt &lt;key&gt; &lt;pass&gt; &lt;datafile&gt;
    &lt;sigfile&gt; [k=v]*
  
  keyctl watch [-f&lt;filters&gt;] &lt;key&gt;
  
  keyctl watch_add &lt;fd&gt; &lt;key&gt;
  
  keyctl watch_rm &lt;fd&gt; &lt;key&gt;
  
  keyctl watch_session [-f &lt;filters&gt;] [-n &lt;name&gt;] \
  
   &lt;notifylog&gt; &lt;gclog&gt; &lt;fd&gt; &lt;prog&gt; [&lt;arg1&gt;
    &lt;arg2&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p>This program is used to control the key management facility in various ways using a variety of subcommands.</p> <h2>KEY IDENTIFIERS</h2>
<p>The key identifiers passed to or returned from keyctl are, in general, positive integers. There are, however, some special values with special meanings that can be passed as arguments:</p>
<dl> 
<dt>No key: <b>0</b></dt> 
 
<dt>Thread keyring: <b>@t</b> or <b>-1</b></dt> 
<dd>Each thread may have its own keyring. This is searched first, before all others. The thread keyring is replaced by (v)fork, exec and clone.</dd> 
<dt>Process keyring: <b>@p</b> or <b>-2</b></dt> 
<dd>Each process (thread group) may have its own keyring. This is shared between all members of a group and will be searched after the thread keyring. The process keyring is replaced by (v)fork and exec.</dd> 
<dt>Session keyring: <b>@s</b> or <b>-3</b></dt> 
<dd>Each process subscribes to a session keyring that is inherited across (v)fork, exec and clone. This is searched after the process keyring. Session keyrings can be named and an extant keyring can be joined in place of a process's current session keyring.</dd> 
<dt>User specific keyring: <b>@u</b> or <b>-4</b></dt> 
<dd>This keyring is shared between all the processes owned by a particular user. It isn't searched directly, but is normally linked to from the session keyring.</dd> 
<dt>User default session keyring: <b>@us</b> or <b>-5</b></dt> 
<dd>This is the default session keyring for a particular user. Login processes that change to a particular user will bind to this session until another session is set.</dd> 
<dt>Group specific keyring: <b>@g</b> or <b>-6</b></dt> 
<dd>This is a place holder for a group specific keyring, but is not actually implemented yet in the kernel.</dd> 
<dt>Assumed request_key authorisation key: <b>@a</b> or <b>-7</b></dt> 
<dd>This selects the authorisation key provided to the <b>request_key</b>() helper to permit it to access the callers keyrings and instantiate the target key.</dd> 
<dt>Keyring by name: <b>%:&lt;name&gt;</b></dt> 
<dd>A named keyring. This will be searched for in the process's keyrings and in <i>/proc/keys</i>.</dd> 
<dt>Key by name: <b>%&lt;type&gt;:&lt;name&gt;</b></dt> 
<dd>A named key of the given type. This will be searched for in the process's keyrings and in <i>/proc/keys</i>.</dd>
</dl> <h2>COMMAND SYNTAX</h2>
<p>Any non-ambiguous shortening of a command name may be used in lieu of the full command name. This facility should not be used in scripting as new commands may be added in future that then cause ambiguity.</p> <h3>Display the package version number</h3>
<p><b>keyctl --version</b></p>
<p>This command prints the package version number and build date and exits:</p>
 <pre>$ keyctl --version
keyctl from keyutils-1.5.3 (Built 2011-08-24)</pre> <h3>Query subsystem capabilities</h3>
<pre><b>keyctl</b> supports
<b>keyctl</b> supports --raw
<b>keyctl</b> supports &lt;cap&gt;</pre>
<p>This command can list the available capabilities:</p>
 <pre>$ keyctl supports
have_capabilities=0
have_persistent_keyrings=1
have_dh_compute=1
have_public_key=1</pre> <p>produce a raw hex dump of the capabilities list:</p>
 <pre>$ keyctl supports --raw
ff0f</pre> <p>or query a specific capability:</p>
 <pre>$ keyctl supports pkey
echo $?
0</pre> <p>which exits 0 if the capability is supported, 1 if it isn't and 3 if the name is not recognised. The capabilities supported are:</p>
<dl> 
<dt><b>capabilities</b></dt> 
<dd>The kernel supports capability querying. If not, the other capabilities will be queried as best libkeyutils can manage.</dd> 
<dt><b>persistent_keyrings</b></dt> 
<dd>The kernel supports persistent keyrings.</dd> 
<dt><b>dh_compute</b></dt> 
<dd>The kernel supports Diffie-Hellman computation operations.</dd> 
<dt><b>public_key</b></dt> 
<dd>The kernel supports public key operations.</dd> 
<dt><b>big_key_type</b></dt> 
<dd>The kernel supports the big_key key type.</dd> 
<dt><b>key_invalidate</b></dt> 
<dd>The kernel supports the invalidate key operaiton.</dd> 
<dt><b>restrict_keyring</b></dt> 
<dd>The kernel supports the restrict_keyring operation.</dd> 
<dt><b>move_key</b></dt> 
<dd>The kernel supports the move key operation.</dd> 
<dt><b>ns_keyring_name</b></dt> 
<dd>Keyring names are segregated according to the user-namespace in which the keyrings are created.</dd> 
<dt><b>ns_key_tag</b></dt> 
<dd>Keys can get tagged with namespace tags, allowing keys with the same type and description, but different namespaces to coexist in the same keyring. Tagging is done automatically according to the key type.  </dd>
</dl> <h3>Show actual key or keyring ID</h3>
<p><b>keyctl id [&lt;key&gt;]</b></p>
<p>This command looks up the real ID of a key or keyring from the identifier given, which is typically a symbolic ID such as &quot;@s&quot; indicating the session keyring, but can also be a numeric ID or &quot;%type:desc&quot; notation. If a special keyring is specified that isn't created yet, an error will be given rather than causing that keyring to be created.</p>
 <h3>Show process keyrings</h3>
<p><b>keyctl show [-x] [&lt;keyring&gt;]</b></p>
<p>By default this command recursively shows what keyrings a process is subscribed to and what keys and keyrings they contain. If a keyring is specified then that keyring will be dumped instead. If <b>-x</b> is specified then the keyring IDs will be dumped in hex instead of decimal.</p> <h3>Add a key to a keyring</h3>
<p><b>keyctl add</b> [-x] &lt;type&gt; &lt;desc&gt; &lt;data&gt; &lt;keyring&gt; <br/> <b>keyctl padd</b> [-x] &lt;type&gt; &lt;desc&gt; &lt;keyring&gt;</p>
<p>This command creates a key of the specified type and description; instantiates it with the given data and attaches it to the specified keyring. It then prints the new key's ID on stdout:</p>
 <pre>$ keyctl add user mykey stuff @u
26</pre> <p>The <b>padd</b> variant of the command reads the data from stdin rather than taking it from the command line:</p>
 <pre>$ echo -n stuff | keyctl padd user mykey @u
26</pre> <p>If <b>-x</b> is given, then the data is hex-decoded with whitespace being discarded.</p>
 <h3>Request a key</h3>
<p><b>keyctl request</b> &lt;type&gt; &lt;desc&gt; [&lt;dest_keyring&gt;] <br/> <b>keyctl request2</b> &lt;type&gt; &lt;desc&gt; &lt;info&gt; [&lt;dest_keyring&gt;] <br/> <b>keyctl prequest2</b> &lt;type&gt; &lt;desc&gt; [&lt;dest_keyring&gt;]</p>
<p>These three commands request the lookup of a key of the given type and description. The process's keyrings will be searched, and if a match is found the matching key's ID will be printed to stdout; and if a destination keyring is given, the key will be added to that keyring also.</p>
<p>If there is no key, the first command will simply return the error ENOKEY and fail. The second and third commands will create a partial key with the type and description, and call out to <i>/sbin/request-key</i> with that key and the extra information supplied. This will then attempt to instantiate the key in some manner, such that a valid key is obtained.</p>
<p>The third command is like the second, except that the callout information is read from stdin rather than being passed on the command line.</p>
<p>If a valid key is obtained, the ID will be printed and the key attached as if the original search had succeeded.</p>
<p>If there wasn't a valid key obtained, a temporary negative key will be attached to the destination keyring if given and the error &quot;Requested key not available&quot; will be given.</p>
 <pre>$ keyctl request2 user debug:hello wibble
23
$ echo -n wibble | keyctl prequest2 user debug:hello
23
$ keyctl request user debug:hello
23</pre> <h3>Update a key</h3>
<p><b>keyctl update</b> [-x] &lt;key&gt; &lt;data&gt; <br/> <b>keyctl pupdate</b> [-x] &lt;key&gt;</p>
<p>This command replaces the data attached to a key with a new set of data. If the type of the key doesn't support update then error &quot;Operation not supported&quot; will be returned.</p>
 <pre>$ keyctl update 23 zebra</pre> <p>The <b>pupdate</b> variant of the command reads the data from stdin rather than taking it from the command line:</p>
 <pre>$ echo -n zebra | keyctl pupdate 23
$ echo 616263313233 | keyctl pupdate -x 23</pre> <p>If <b>-x</b> is given, then the data is hex-decoded with whitespace being discarded.</p>
 <h3>Create a keyring</h3>
<p><b>keyctl newring</b> &lt;name&gt; &lt;keyring&gt;</p>
<p>This command creates a new keyring of the specified name and attaches it to the specified keyring. The ID of the new keyring will be printed to stdout if successful.</p>
 <pre>$ keyctl newring squelch @us
27</pre> <h3>Revoke a key</h3>
<p><b>keyctl revoke</b> &lt;key&gt;</p>
<p>This command marks a key as being revoked. Any further operations on that key (apart from unlinking it) will return error &quot;Key has been revoked&quot;.</p>
 <pre>$ keyctl revoke 26
$ keyctl describe 26
keyctl_describe: Key has been revoked</pre> <h3>Clear a keyring</h3>
<p><b>keyctl clear</b> &lt;keyring&gt;</p>
<p>This command unlinks all the keys attached to the specified keyring. Error &quot;Not a directory&quot; will be returned if the key specified is not a keyring.</p>
 <pre>$ keyctl clear 27</pre> <h3>Link a key to a keyring</h3>
<p><b>keyctl link</b> &lt;key&gt; &lt;keyring&gt;</p>
<p>This command makes a link from the key to the keyring if there's enough capacity to do so. Error &quot;Not a directory&quot; will be returned if the destination is not a keyring. Error &quot;Permission denied&quot; will be returned if the key doesn't have link permission or the keyring doesn't have write permission. Error &quot;File table overflow&quot; will be returned if the keyring is full. Error &quot;Resource deadlock avoided&quot; will be returned if an attempt was made to introduce a recursive link.</p>
 <pre>$ keyctl link 23 27
$ keyctl link 27 27
keyctl_link: Resource deadlock avoided</pre> <h3>Unlink a key from a keyring or the session keyring tree</h3>
<p><b>keyctl unlink</b> &lt;key&gt; [&lt;keyring&gt;]</p>
<p>If the keyring is specified, this command removes a link to the key from the keyring. Error &quot;Not a directory&quot; will be returned if the destination is not a keyring. Error &quot;Permission denied&quot; will be returned if the keyring doesn't have write permission. Error &quot;No such file or directory&quot; will be returned if the key is not linked to by the keyring.</p>
<p>If the keyring is not specified, this command performs a depth-first search of the session keyring tree and removes all the links to the nominated key that it finds (and that it is permitted to remove). It prints the number of successful unlinks before exiting.</p>
 <pre>$ keyctl unlink 23 27</pre> <h3>Move a key between keyrings.</h3>
<p><b>keyctl move</b> [-f] &lt;key&gt; &lt;from_keyring&gt; &lt;to_keyring&gt;</p>
<p>This command moves a key from one keyring to another, atomically combining &quot;keyctl unlink &lt;key&gt; &lt;from_keyring&gt;&quot; and &quot;keyctl link &lt;key&gt; &lt;to_keyring&gt;&quot;.</p>
<p>If the &quot;-f&quot; flag is present, any matching key will be displaced from &quot;to_keyring&quot;; if not present, the command will fail with the error message &quot;File exists&quot; if the key would otherwise displace another key from &quot;to_keyring&quot;.</p>
 <pre>$ keyctl move 23 27 29
$ keyctl move -f 71 @u @s</pre> <h3>Search a keyring</h3>
<p><b>keyctl search</b> &lt;keyring&gt; &lt;type&gt; &lt;desc&gt; [&lt;dest_keyring&gt;]</p>
<p>This command non-recursively searches a keyring for a key of a particular type and description. If found, the ID of the key will be printed on stdout and the key will be attached to the destination keyring if present. Error &quot;Requested key not available&quot; will be returned if the key is not found.</p>
 <pre>$ keyctl search @us user debug:hello
23
$ keyctl search @us user debug:bye
keyctl_search: Requested key not available</pre> <h3>Restrict a keyring</h3>
<p><b>keyctl restrict_keyring</b> &lt;keyring&gt; [&lt;type&gt; [&lt;restriction&gt;]]</p>
<p>This command limits the linkage of keys to the given keyring using a provided restriction scheme. The scheme is associated with a given key type, with further details provided in the restriction option string. Options typically contain a restriction name possibly followed by key ids or other data relevant to the restriction. If no restriction scheme is provided, the keyring will reject all links.</p>
 <pre>$ keyctl restrict_keyring $1 asymmetric builtin_trusted</pre> <h3>Read a key</h3>
<p><b>keyctl read</b> &lt;key&gt; <br/> <b>keyctl pipe</b> &lt;key&gt; <br/> <b>keyctl print</b> &lt;key&gt;</p>
<p>These commands read the payload of a key. &quot;read&quot; prints it on stdout as a hex dump, &quot;pipe&quot; dumps the raw data to stdout and &quot;print&quot; dumps it to stdout directly if it's entirely printable or as a hexdump preceded by &quot;:hex:&quot; if not.</p>
<p>If the key type does not support reading of the payload, then error &quot;Operation not supported&quot; will be returned.</p>
 <pre>$ keyctl read 26
1 bytes of data in key:
62
$ keyctl print 26
b
$ keyctl pipe 26
b$</pre> <h3>List a keyring</h3>
<p><b>keyctl list</b> &lt;keyring&gt; <br/> <b>keyctl rlist</b> &lt;keyring&gt;</p>
<p>These commands list the contents of a key as a keyring. &quot;list&quot; pretty prints the contents and &quot;rlist&quot; just produces a space-separated list of key IDs.</p>
<p>No attempt is made to check that the specified keyring is a keyring.</p>
 <pre>$ keyctl list @us
2 keys in keyring:
       22: vrwsl----------  4043    -1 keyring: _uid.4043
       23: vrwsl----------  4043  4043 user: debug:hello
$ keyctl rlist @us
22 23</pre> <h3>Describe a key</h3>
<p><b>keyctl describe</b> &lt;keyring&gt; <br/> <b>keyctl rdescribe</b> &lt;keyring&gt; [sep]</p>
<p>These commands fetch a description of a keyring. &quot;describe&quot; pretty prints the description in the same fashion as the &quot;list&quot; command; &quot;rdescribe&quot; prints the raw data returned from the kernel.</p>
 <pre>$ keyctl describe @us
       -5: vrwsl----------  4043    -1 keyring: _uid_ses.4043
$ keyctl rdescribe @us
keyring;4043;-1;3f1f0000;_uid_ses.4043</pre> <p>The raw string is &quot;&lt;type&gt;;&lt;uid&gt;;&lt;gid&gt;;&lt;perms&gt;;&lt;description&gt;&quot;, where <i>uid</i> and <i>gid</i> are the decimal user and group IDs, <i>perms</i> is the permissions mask in hex, <i>type</i> and <i>description</i> are the type name and description strings (neither of which will contain semicolons).</p> <h3>Change the access controls on a key</h3>
<p><b>keyctl chown</b> &lt;key&gt; &lt;uid&gt; <br/> <b>keyctl chgrp</b> &lt;key&gt; &lt;gid&gt;</p>
<p>These two commands change the UID and GID associated with evaluating a key's permissions mask. The UID also governs which quota a key is taken out of.</p>
<p>The chown command is not currently supported; attempting it will earn the error &quot;Operation not supported&quot; at best.</p>
<p>For non-superuser users, the GID may only be set to the process's GID or a GID in the process's groups list. The superuser may set any GID it likes.</p>
 <pre>$ sudo keyctl chown 27 0
keyctl_chown: Operation not supported
$ sudo keyctl chgrp 27 0</pre> <h3>Set the permissions mask on a key</h3>
<p><b>keyctl setperm</b> &lt;key&gt; &lt;mask&gt;</p>
<p>This command changes the permission control mask on a key. The mask may be specified as a hex number if it begins &quot;0x&quot;, an octal number if it begins &quot;0&quot; or a decimal number otherwise.</p>
<p>The hex numbers are a combination of:</p>
 <pre>Possessor UID       GID       Other     Permission Granted
========  ========  ========  ========  ==================
01000000  00010000  00000100  00000001  View
02000000  00020000  00000200  00000002  Read
04000000  00040000  00000400  00000004  Write
08000000  00080000  00000800  00000008  Search
10000000  00100000  00001000  00000010  Link
20000000  00200000  00002000  00000020  Set Attribute
3f000000  003f0000  00003f00  0000003f  All</pre> <p><i>View</i> permits the type, description and other parameters of a key to be viewed.</p>
<p><i>Read</i> permits the payload (or keyring list) to be read if supported by the type.</p>
<p><i>Write</i> permits the payload (or keyring list) to be modified or updated.</p>
<p><i>Search</i> on a key permits it to be found when a keyring to which it is linked is searched.</p>
<p><i>Link</i> permits a key to be linked to a keyring.</p>
<p><i>Set Attribute</i> permits a key to have its owner, group membership, permissions mask and timeout changed.</p>
 <pre>$ keyctl setperm 27 0x1f1f1f00</pre> <h3>Start a new session with fresh keyrings</h3>
<p><b>keyctl session</b> <br/> <b>keyctl session</b> - [&lt;prog&gt; &lt;arg1&gt; &lt;arg2&gt; ...] <br/> <b>keyctl session</b> &lt;name&gt; [&lt;prog&gt; &lt;arg1&gt; &lt;arg2&gt; ...]</p>
<p>These commands join or create a new keyring and then run a shell or other program with that keyring as the session key.</p>
<p>The variation with no arguments just creates an anonymous session keyring and attaches that as the session keyring; it then exec's $SHELL.</p>
<p>The variation with a dash in place of a name creates an anonymous session keyring and attaches that as the session keyring; it then exec's the supplied command, or $SHELL if one isn't supplied.</p>
<p>The variation with a name supplied creates or joins the named keyring and attaches that as the session keyring; it then exec's the supplied command, or $SHELL if one isn't supplied.</p>
 <pre>$ keyctl rdescribe @s
keyring;4043;-1;3f1f0000;_uid_ses.4043
$ keyctl session
Joined session keyring: 28
$ keyctl rdescribe @s
keyring;4043;4043;3f1f0000;_ses.24082
$ keyctl session -
Joined session keyring: 29
$ keyctl rdescribe @s
keyring;4043;4043;3f1f0000;_ses.24139
$ keyctl session - keyctl rdescribe @s
Joined session keyring: 30
keyring;4043;4043;3f1f0000;_ses.24185
$ keyctl session fish
Joined session keyring: 34
$ keyctl rdescribe @s
keyring;4043;4043;3f1f0000;fish
$ keyctl session fish keyctl rdesc @s
Joined session keyring: 35
keyring;4043;4043;3f1f0000;fish</pre> <h3>Instantiate a key</h3>
<p><b>keyctl instantiate</b> [-x] &lt;key&gt; &lt;data&gt; &lt;keyring&gt; <br/> <b>keyctl pinstantiate</b> [-x] &lt;key&gt; &lt;keyring&gt; <br/> <b>keyctl negate</b> &lt;key&gt; &lt;timeout&gt; &lt;keyring&gt; <br/> <b>keyctl reject</b> &lt;key&gt; &lt;timeout&gt; &lt;error&gt; &lt;keyring&gt;</p>
<p>These commands are used to attach data to a partially set up key (as created by the kernel and passed to <i>/sbin/request-key</i>). &quot;instantiate&quot; marks a key as being valid and attaches the data as the payload. &quot;negate&quot; and &quot;reject&quot; mark a key as invalid and sets a timeout on it so that it'll go away after a while. This prevents a lot of quickly sequential requests from slowing the system down overmuch when they all fail, as all subsequent requests will then fail with error &quot;Requested key not found&quot; (if negated) or the specified error (if rejected) until the negative key has expired.</p>
<p>Reject's error argument can either be a UNIX error number or one of <b></b>'<b>rejected</b>', '<b>expired</b>' or '<b>revoked</b>'.</p>
<p>The newly instantiated key will be attached to the specified keyring.</p>
<p>These commands may only be run from the program run by request-key - a special authorisation key is set up by the kernel and attached to the request-key's session keyring. This special key is revoked once the key to which it refers has been instantiated one way or another.</p>
 <pre>$ keyctl instantiate $1 &quot;Debug $3&quot; $4
$ keyctl negate $1 30 $4
$ keyctl reject $1 30 64 $4</pre> <p>The <b>pinstantiate</b> variant of the command reads the data from stdin rather than taking it from the command line:</p>
 <pre>$ echo -n &quot;Debug $3&quot; | keyctl pinstantiate $1 $4</pre> <p>If <b>-x</b> is given, then the data is hex-decoded with whitespace being discarded:</p>
 <pre>$ echo 01 02 03 04 | keyctl pinstantiate -x $1 $4</pre>  <h3>Set the expiry time on a key</h3>
<p><b>keyctl timeout</b> &lt;key&gt; &lt;timeout&gt;</p>
<p>This command is used to set the timeout on a key, or clear an existing timeout if the value specified is zero. The timeout is given as a number of seconds into the future.</p>
 <pre>$ keyctl timeout $1 45</pre> <h3>Retrieve a key's security context</h3>
<p><b>keyctl security</b> &lt;key&gt;</p>
<p>This command is used to retrieve a key's LSM security context. The label is printed on stdout.</p>
 <pre>$ keyctl security @s
unconfined_u:unconfined_r:unconfined_t:s0-s0:c0.c1023</pre> <h3>Give the parent process a new session keyring</h3>
<p><b>keyctl new_session [&lt;name&gt;]</b></p>
<p>This command is used to give the invoking process (typically a shell) a new session keyring, discarding its old session keyring. If a name is given, the keyring is given that name, otherwise it will be given a name of &quot;_ses&quot; and will not be manually joinable.</p>
 <pre>$  keyctl session foo
Joined session keyring: 723488146
$  keyctl show
Session Keyring
       -3 --alswrv      0     0  keyring: foo
$  keyctl new_session
490511412
$  keyctl show
Session Keyring
       -3 --alswrv      0     0  keyring: _ses</pre> <p>Note that this affects the <i>parent</i> of the process that invokes the system call, and so may only affect processes with matching credentials. Furthermore, the change does not take effect till the parent process next transitions from kernel space to user space - typically when the <b>wait</b>() system call returns.</p>
 <h3>Remove dead keys from the session keyring tree</h3>
<p><b>keyctl reap</b></p>
<p>This command performs a depth-first search of the caller's session keyring tree and attempts to unlink any key that it finds that is inaccessible due to expiry, revocation, rejection or negation. It does not attempt to remove live keys that are unavailable simply due to a lack of granted permission.</p>
<p>A key that is designated reapable will only be removed from a keyring if the caller has Write permission on that keyring, and only keyrings that grant Search permission to the caller will be searched.</p>
<p>The command prints the number of keys reaped before it exits. If the <b>-v</b> flag is passed then the reaped keys are listed as they're being reaped, together with the success or failure of the unlink.</p> <h3>Remove matching keys from the session keyring tree</h3>
<p><b>keyctl</b> purge &lt;type&gt; <br/> <b>keyctl</b> purge [-i] [-p] &lt;type&gt; &lt;desc&gt; <br/> <b>keyctl</b> purge -s &lt;type&gt; &lt;desc&gt;</p>
<p>These commands perform a depth-first search to find matching keys in the caller's session keyring tree and attempts to unlink them. The number of keys successfully unlinked is printed at the end.</p>
<p>The keyrings must grant Read and View permission to the caller to be searched, and the keys to be removed must also grant View permission. Keys can only be removed from keyrings that grant Write permission.</p>
<p>The first variant purges all keys of the specified type.</p>
<p>The second variant purges all keys of the specified type that also match the given description literally. The -i flag allows a case-independent match and the -p flag allows a prefix match.</p>
<p>The third variant purges all keys of the specified type and matching description using the key type's comparator in the kernel to match the description. This permits the key type to match a key with a variety of descriptions.</p> <h3>Get persistent keyring</h3>
<p><b>keyctl</b> get_persistent &lt;keyring&gt; [&lt;uid&gt;]</p>
<p>This command gets the persistent keyring for either the current UID or the specified UID and attaches it to the nominated keyring. The persistent keyring's ID will be printed on stdout.</p>
<p>The kernel will create the keyring if it doesn't exist and every time this command is called, will reset the expiration timeout on the keyring to the value in:</p>
<div>/proc/sys/kernel/keys/persistent_keyring_expiry</div>
<p>(by default three days). Should the timeout be reached, the persistent keyring will be removed and everything it pins can then be garbage collected.</p>
<p>If a UID other than the process's real or effective UIDs is specified, then an error will be given if the process does not have the CAP_SETUID capability.</p> <h3>Compute a Diffie-Hellman shared secret or public key</h3>
<p><b>keyctl</b> dh_compute &lt;private&gt; &lt;prime&gt; &lt;base&gt;</p>
<p>This command computes either a Diffie-Hellman shared secret or the public key corresponding to the provided private key using the payloads of three keys. The computation is:</p>
<div>base ^ private (mod prime)</div>
<p>The three inputs must be user keys with read permission. If the provided base key contains the shared generator value, the public key will be computed. If the provided base key contains the remote public key value, the shared secret will be computed.</p>
<p>The result is printed to stdout as a hex dump.</p>
 <pre>$ keyctl dh_compute $1 $2 $3
8 bytes of data in result:
00010203 04050607</pre>  <h3>Compute a Diffie-Hellman shared secret and derive key material</h3>
<p><b>keyctl</b> dh_compute_kdf &lt;private&gt; &lt;prime&gt; &lt;base&gt; &lt;output_length&gt; &lt;hash_type&gt;</p>
<p>This command computes a Diffie-Hellman shared secret and derives key material from the shared secret using a key derivation function (KDF). The shared secret is derived as outlined above and is input to the KDF using the specified hash type. The hash type must point to a hash name known to the kernel crypto API.</p>
<p>The operation derives key material of the length specified by the caller.</p>
<p>The operation is compliant to the specification of SP800-56A.</p>
<p>The result is printed to stdout as hex dump.</p> <h3>Compute a Diffie-Hellman shared secret and apply KDF with other input</h3>
<p><b>keyctl</b> dh_compute_kdf_oi [-x] &lt;private&gt; &lt;prime&gt; &lt;base&gt; &lt;output_length&gt; &lt;hash_type&gt;</p>
<p>This command is identical to the command <i>dh_compute_kdf</i> to generate a Diffie-Hellman shared secret followed by a key derivation operation. This command allows the caller to provide the other input data (OI data) compliant to SP800-56A via stdin.</p>
<p>If <b>-x</b> is given, then the data passed to stdin is hex-decoded with whitespace being discarded.</p>
 <h3>Perform public-key operations with an asymmetric key</h3>
<p><b>keyctl</b> pkey_query &lt;key&gt; &lt;pass&gt; [k=v]* <br/> <b>keyctl</b> pkey_encrypt &lt;key&gt; &lt;pass&gt; &lt;datafile&gt; [k=v]* &gt; &lt;encfile&gt; <br/> <b>keyctl</b> pkey_decrypt &lt;key&gt; &lt;pass&gt; &lt;encfile&gt; [k=v]* &gt; &lt;datafile&gt; <br/> <b>keyctl</b> pkey_sign &lt;key&gt; &lt;pass&gt; &lt;datafile&gt; [k=v]* &gt; &lt;sigfile&gt; <br/> <b>keyctl</b> pkey_verify &lt;key&gt; &lt;pass&gt; &lt;datafile&gt; &lt;sigfile&gt; [k=v]*</p>
<p>These commands query an asymmetric key, encrypt data with it, decrypt the encrypted data, generate a signature over some data and verify that signature. For encrypt, decrypt and sign, the resulting data is written to stdout; verify reads the data and the signature files and compares them.</p>
<p>[<b>!</b>] NOTE that the data is of very limited capacity, with no more bits than the size of the key. For signatures, the caller is expected to digest the actual data and pass in the result of the digest as the datafile. The name of the digest should be specified on the end of the command line as &quot;hash=&lt;name&gt;&quot;.</p>
<p>The <i>key</i> ID indicates the key to use; <i>pass</i> is a placeholder for future password provision and should be &quot;0&quot; for the moment; <i>datafile</i> is the unencrypted data to be encrypted, signed or to have its signature checked; <i>encfile</i> is a file containing encrypted data; and <i>sigfile</i> is a file containing a signature.</p>
<p>A list of parameters in &quot;key[=val]&quot; form can be included on the end of the command line. These specify things like the digest algorithm used (&quot;hash=&lt;name&gt;&quot;) or the encoding form (&quot;enc=&lt;type&gt;&quot;).</p>
 <pre>k=`keyctl padd asymmetric &quot;&quot; @s &lt;key.pkcs8.der`
keyctl pkey_query $k 0 enc=pkcs1 hash=sha256
keyctl pkey_encrypt $k 0 foo.hash enc=pkcs1 &gt;foo.enc
keyctl pkey_decrypt $k 0 foo.enc enc=pkcs1 &gt;foo.hash
keyctl pkey_sign $k 0 foo.hash enc=pkcs1 hash=sha256 &gt;foo.sig
keyctl pkey_verify $k 0 foo.hash foo.sig enc=pkcs1 hash=sha256</pre> <p>See <a href="/docs/linux/man/7-asymmetric-key/">asymmetric-key</a>(7) for more information.</p>
 <h3>Change notifications</h3>
<p><b>keyctl</b> watch [-f&lt;filters&gt;] &lt;key&gt; <br/> <b>keyctl</b> watch_session [-f &lt;filters&gt;] [-n &lt;name&gt;] \ <br/> &lt;notifylog&gt; &lt;gclog&gt; &lt;fd&gt; &lt;prog&gt; [&lt;arg1&gt; &lt;arg2&gt; ...] <b>keyctl</b> watch_add &lt;fd&gt; &lt;key&gt; <br/> <b>keyctl</b> watch_rm &lt;fd&gt; &lt;key&gt; <br/>
</p>
<p>The <b>watch</b> command watches a single key, printing notifications to stdout until the key is destroyed. Filters can be employed to cut down the events that will be delivered. The <i>filter</i> string is a series of letters, each one of which enables a particular event subtype:</p>
 <pre><b>i</b> - The key has been instantiated
<b>p</b> - The key has been updated
<b>l</b> - A link has been added to a keyring
<b>n</b> - A link has been removed from a keyring
<b>c</b> - A keyring has been cleared
<b>r</b> - A key has been revoked
<b>v</b> - A key has been invalidated
<b>s</b> - A key has had its attributes changed</pre> <p>The output of the command looks like:</p>
 <pre>&lt;<i>keyid</i>&gt; &lt;<i>event</i>&gt; [&lt;<i>aux</i>&gt;]</pre> <p>Where <i>keyid</i> is the primary subject of the notification, <i>op</i> is the event and <i>aux</i> is the secondary key if there is one (such as link where the primary key is the keyring secondary key is the key being linked in to it). For example:</p>
 <pre>255913279 link 340681059
255913279 clr</pre> <p>An additional notication is generated when a key being watched is garbage collected, e.g.:</p>
 <pre>255913279 gc</pre> <p>The <b>watch_session</b> command creates a new session keyring, with name <i>name</i> if given, watches it for notifications and runs program <i>prog</i> with it. The program is given the specified arguments.</p>
<p>A second process is forked off to monitor the notifications. The output from that is directed to the files <i>notifylog</i> for most notifications and <i>gclog</i> for key removal notifications (which are asynchronous and may be deferred).</p>
<p>The <b>watch_queue</b>(7) device is exported to the program attached to fd number <i>fd</i>. This can be passed by the other two commands.</p>
<p>The <b>watch_add</b> command adds a watch on <i>key</i> to the <b>watch_queue</b> attached to <i>fd</i> as exported by watch_session and the <b>watch_rm</b> caommand removes it. A watch_queue can handle multiple keys and even non-keys sources as well.</p>

 <h2>ERRORS</h2>
<p>There are a number of common errors returned by this program:</p>
<p>&quot;Not a directory&quot; - a key wasn't a keyring.</p>
<p>&quot;Requested key not found&quot; - the looked for key isn't available.</p>
<p>&quot;Key has been revoked&quot; - a revoked key was accessed.</p>
<p>&quot;Key has expired&quot; - an expired key was accessed.</p>
<p>&quot;Permission denied&quot; - permission was denied by a UID/GID/mask combination.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b>request-key.conf</b>(5), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)</p>
