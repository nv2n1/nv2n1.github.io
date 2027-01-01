---
title: "rpm-lua(7)"
name: "rpm-lua"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rpm-lua/"
description: "rpm-lua – RPM embedded Lua interpreter"
---

<p>rpm-lua – RPM embedded Lua interpreter</p> <h2>SYNOPSIS</h2>
<p>%scriptlet -p &lt;lua&gt;</p><p>%{lua:...}</p><h2>DESCRIPTION</h2>
<p>Lua is a general purpose programming language specifically designed for embedding in other programs, and RPM includes an embedded Lua interpreter for use in advanced <b>rpm-macros</b>(7) and transaction scriptlets.</p>
<p>The embedded Lua interpreter makes possible various things that are hard or impossible with plain macros or external shell scripts, such as help eliminate dependency loops from package scriptlets.</p> <h2>MACROS</h2> <h3>Accessing macros</h3>
<p>The <b>rpm</b> extension has various functions for dealing with macros, but the most convenient way to access <b>rpm-macroproc</b>(7) from the RPM Lua environment is via the global <b>macros</b> table.</p>
<p>Lua makes no difference between table index and field name syntaxes so <b>macros.foo</b> and <b>macros['foo']</b> are equivalent, use what better suits the purpose.</p>
<p>Like any real Lua table, non-existent items are returned as <b>nil</b>, and assignment can be used to define or undefine macros.</p>
<p>Example:</p> <pre>if not macros.yours then
    macros.my = 'my macro'
end
local v = { '_libdir', '_bindir', '_xbindir' }
for _, v in ipairs(v) do
    if not macros[v] then
        macros[v] = 'default'
    end
end</pre> <p>All macros share the same global Lua execution environment.</p> <h3>Calling parametric macros</h3>
<p>Parametric macros (including all built-in macros) can be called in a Lua native manner via the <b>macros</b> table, with either <b>macros.</b><i>NAME</i><b>()</b> or <b>macros[</b><i>NAME</i><b>]()</b> syntax.</p>
<p>Arguments are passed through a single argument, which is either</p>
<ul> <li>a single string, in which case it's expanded and split with the macro-native rules</li> <li>a table, in which case the table contents are used as literal arguments that are not expanded in any way</li>
</ul>
<p>Example 1:</p> <pre>macros.with('foo')</pre> <p>Example 2:</p> <pre>macros.dostuff({'one', 'two', 'three'})</pre> <h3>Returning data</h3>
<p>By definition, anything <b>print()</b>'ed in Lua will end up in the macro expansion. Lua macros can also <b>return</b> their output, which makes programming helper macros look more natural.</p>
<p>Example:</p> <pre>%sum() %{lua:
   local v = 0
   for _, a in ipairs(arg) do
       v = v + tonumber(a)
   end
   return v
}</pre> <h3>Options and arguments</h3>
<p>Parametric Lua macros receive their options and arguments as two local tables <b>opt</b> and <b>arg</b>, where <b>opt</b> holds processed option values keyed by the option character, and <b>arg</b> contains arguments numerically indexed.</p>
<p>These tables are always present regardless of whether options or arguments were actually passed to simplify use.</p>
<p>Example:</p> <pre>%foo(a:b) %{lua:
if opt.b then
   print('do b')
else
   print('or not')
end
if opt.a == 's' then
   print('do s')
end
if #arg == 0 then
   print('no arguments :(')
else
   for i = 1, #arg do
      print(arg[i])
   end
end
}</pre> <h2>SCRIPTLETS</h2>
<p>The internal Lua can be used as the interpreter of RPM any transaction scriptlets, including triggers and file triggers:</p>
<p>Example:</p> <pre>%pre -p &lt;lua&gt;
print('Hello from Lua')</pre> <p>While the venerable <i>/bin/sh</i> is usually more convenient for packaging related scripting activities, the embedded Lua interpreter has some unique advantages for transaction scriptlets: they add no extra dependencies to the packages and so can help eliminate dependency loops. This can be a crucial difference in the early &quot;bootstrap&quot; package set in an initial install.</p>
<p>In particular, an embedded Lua script is the only generally usable option in <b>%pretrans</b> scriplets during the initial installation of a system.</p>
<p>Embedded Lua is also much faster than executing a potentially heavyweight interpreter just to run a couple of lines of shell script.</p>
<p>Note: scriptlets using the internal Lua should not make assumptions about sharing the execution environment with other scriptlets.</p> <h3>Arguments</h3>
<p>Scriptlet arguments are accessible from a global <b>arg</b> table.</p>
<p>Note: in Lua, indexes customarily start at 1 (one) instead of 0 (zero), and for the better or worse, the RPM implementation follows this practise. Thus the scriptlet arg indexes are off by one from general expectation based on traditional scriptlet arguments. The argument containing number of installed package instances is <b>arg[2]</b> and the similar argument for trigger targets is <b>arg[3]</b>, vs the traditional <b>$1</b> and <b>$2</b> in shell scripts.</p>
<p>Example:</p> <pre>%postun -p &lt;lua&gt;
if arg[2] == 0  then
    print(&quot;erasing&quot;)
end</pre> <h3>Relocatable packages</h3>
<p>Scriptlets of relocatable packages additionally carry a global <b>RPM_INSTALL_PREFIX</b> table containing all the possible prefixes of the package.</p>
<p>Added: 4.18.0</p> <h3>Exit status</h3>
<p>While scriptlets shouldn't be allowed to fail normally, you can signal scriptlet failure status by using Lua's <b>error(</b><i>MSG</i>, [<i>LEVEL</i>]<b>)</b> function if you need to.</p> <h3>File triggers</h3>
<p>Other file triggers receive the triggering paths via standard input, but Lua scriplets need to call the <b>rpm.next_line()</b> function in a loop. This function only exists inside the file trigger running environment.</p> <h2>SPEC FILES</h2>
<p>In the context of a <b>rpm-spec</b>(5) file parse with <b><a href="/docs/linux/man/1-rpmbuild/">rpmbuild</a></b>(1) or <b><a href="/docs/linux/man/1-rpmspec/">rpmspec</a></b>(1), the RPM Lua environment contains the following spec specific global tables:</p>
<p><b>patches</b></p>
<p>The filenames of the patches in the spec, in the order they appeared in the spec.</p>
<p><b>patch_nums</b></p>
<p>The numbers of the patches in the spec, in the order they appeared in the spec.</p>
<p><b>sources</b></p>
<p>The filenames of the sources in the spec, in the order they appeared in the spec.</p>
<p><b>source_nums</b></p>
<p>The numbers of the sources in the spec, in the order they appeared in the spec.</p>
<p>Example:</p> <pre>for i, p in ipairs(patches) do
    print(string.format(&quot;echo %d: %sn&quot;, patch_nums[i], patches[i]))
end</pre> <h2>EXTENSIONS</h2>
<p>In addition to Lua standard libraries (subject to the Lua version RPM is linked to), the following extensions are available in the RPM internal Lua interpreter. These can be used in all contexts where the internal Lua can be used.</p> <h3>rpm extension</h3>
<p>The following RPM specific functions are available:</p>
<p><b>b64decode(</b><i>ARG</i><b>)</b></p>
<p>Perform base64 decoding on argument. See also b64encode().</p><p>Example:</p> <pre>blob = 'binary data'
print(blob)
e = rpm.b64encode(blob)
print(e)
d = rpm.b64decode(e)
print(d)</pre> <p><b>b64encode(</b><i>ARG</i> [, <i>LINELEN</i>]<b>)</b></p>
<p>Perform base64 encoding on argument. Line length may be optionally specified via second argument. See also b64decode().</p>
<p><b>define(&quot;</b><i>NAME</i> <i>BODY</i><b>&quot;)</b></p>
<p>Define a global macro <i>NAME</i> with <i>BODY</i>. See also <b>MACROS</b>.</p><p>Example:</p> <pre>rpm.define('foo 1')</pre> <p><b>execute(</b><i>PATH</i> [, <i>ARG1</i> [,...]<b>)</b></p>
<p>Execute an external command. This is handy for executing external helper commands without depending on the shell. <i>PATH</i> is the command to execute, followed by optional number of arguments to pass to the command.</p><p>For a better control over the process execution and output, see rpm.spawn().</p>
<p>Added: 4.15.0</p>
<p>Example:</p> <pre>rpm.execute('ls', '-l', '/')</pre><p><b>expand(</b><i>ARG</i><b>)</b></p><p>Perform RPM macro expansion on <i>ARG</i> string. See also <b>MACROS</b>.</p><p>Example:</p> <pre>rpm.expand('%{_libdir}/mydir')</pre> <p><b>glob(</b><i>PATTERN</i>, [<i>FLAGS</i>]<b>)</b></p>
<p>Return a table of pathnames matching <i>PATTERN</i>. If <i>FLAGS</i> contains <b>c</b>, return <i>PATTERN</i> in case of no matches.</p><p>Example:</p> <pre>for i, p in ipairs(rpm.glob('*')) do
    print(p)
end</pre> <p><b>interactive()</b></p>
<p>Launch interactive session for testing and debugging. Use <b><a href="/docs/linux/man/1-rpmlua/">rpmlua</a></b>(1) instead.</p><p>Example:</p> <pre>rpm --eval &quot;%{lua: rpm.interactive()}&quot;</pre> <p><b>isdefined(</b><i>NAME</i><b>)</b></p>
<p>Test whether a macro <i>NAME</i> is defined and whether it's parametric, returned in two booleans. See also <b>MACROS</b>. (Added: 4.17.0)</p><p>Example:</p> <pre>if rpm.isdefined('_libdir') then
    ...
end</pre> <p><b>load(</b><i>PATH</i><b>)</b></p>
<p>Load a macro file from given path. Same as the built-in <b>%{load:...}</b> macro.</p><p>Example:</p> <pre>rpm.load('my.macros')</pre> <p><b>open(</b><i>PATH</i>, [<i>MODE</i>[.<i>FLAGS</i>]]<b>)</b></p>
<p>Open a file stream using RPM IO facilities, with support for transparent compression and decompression.</p><p><i>PATH</i> is filename string, optionally followed with <i>MODE</i> string to specify open behavior:</p>
<ul> <li><b>a</b>: open for append</li> <li><b>w</b>: open for writing, truncate</li> <li><b>r</b>: open for reading (default)</li> <li><b>+</b>: open for reading and writing</li> <li><b>x</b>: fail if file exists</li>
</ul>
<p>and optionally followed by <b>rpm-payloadflags</b>(7) for compression and decompression.</p>
<p>Added: 4.17.0</p>
<p>Example:</p> <pre>f = rpm.open('some.txt.gz', 'r.gzdio')
print(f:read())</pre> <p>The returned rpm.fd object has the following methods:</p>
<p><b>fd:close()</b></p>
<p>Close the file stream.</p>
<p>Example:</p> <pre>f = rpm.open('file')
f:close()</pre> <p><b>fd:flush()</b></p>
<p>Flush the file stream.</p>
<p>Example:</p> <pre>f = rpm.open('file', 'w')
f:write('foo')
f:flush()
f:close()</pre> <p><b>fd:read(</b>[<i>LEN</i>]<b>)</b></p>
<p>Read data from the file stream up to <i>LEN</i> bytes or if not specified, the entire file.</p>
<p>Example:</p> <pre>f = rpm.open('/some/file')
print(f:read())</pre> <p><b>fd:seek(</b><i>MODE</i>, <i>OFFSET</i><b>)</b></p>
<p>Reposition the file offset of the stream. <i>MODE</i> is one of <b>set</b>, <b>cur</b> and <b>end</b>, and offset is relative to the mode: absolute, relative to current or relative to end. Not all streams support seeking.</p>
<p>Returns file offset after the operation.</p>
<p>See also <b><a href="/docs/linux/man/3-lseek/">lseek</a></b>(3).</p>
<p>Example:</p> <pre>f = rpm.open('newfile', 'w')
f:seek('set', 555)
f:close()</pre> <p><b>fd:write(</b><i>BUF</i> [, <i>LEN</i>]<b>)</b></p>
<p>Write data in <i>BUF</i> to the file stream, either in its entirety or up to <i>LEN</i> bytes if specified.</p>
<p>Example:</p> <pre>f = rpm.open('newfile', 'w')
f:write('data data')
f:close()</pre> <p><b>fd:reopen(</b><i>MODE</i><b>)</b></p>
<p>Reopen a stream with a new mode (see <b>rpm.open()</b>).</p>
<p>Example:</p> <pre>rpm.open('some.txt.gz')
f = f:reopen('r.gzdio')
print(f:read())}</pre> <p><b>redirect2null(</b><i>FDNO</i><b>)</b> (OBSOLETE)</p>
<p>Redirect file descriptor fdno to /dev/null (prior to 4.16 this was known as posix.redirect2null())</p><p>This function is obsolete and only available for RPM v4 packages for backwards compatibility. Use `rpm.spawn()` or `rpm.execute()` instead.</p>
 <pre>pid = posix.fork()
if pid == 0 then
    posix.redirect2null(2)
    assert(posix.exec('/bin/awk'))
elseif pid &gt; 0 then
    posix.wait(pid)
end</pre> <p><b>spawn(</b>{<i>COMMAND</i>} [, {<i>ACTIONS</i>}]<b>)</b></p>
<p>Spawn, aka execute, an external program.</p><p>{<i>COMMAND</i>} is a table consisting of the command and its arguments. An optional second table can be used to pass various actions related to the command execution, currently supported are:</p>
 <pre>| Action  | Argument(s) | Description
|---------|----------------------
| *stdin* | path        | Redirect standard input to path
| *stdout*| path        | Redirect standard output to path
| *stderr*| path        | Redirect standard error to path</pre> <p>Returns the command exit status: zero on success, or a tuplet of (<b>nil</b>, message, code) on failure.</p>
<p>Added: 4.20</p>
<p>Example:</p> <pre>rpm.spawn({'systemctl', 'restart', 'httpd'}, {stderr='/dev/null'})</pre> <p><b>undefine(</b><i>NAME</i><b>)</b></p>
<p>Undefine a macro. See also <b>MACROS</b>.</p><p>Note that this is only pops the most recent macro definition by the given name from stack, ie there may be still macro definitions by the same name after an undefine operation.</p>
<p>Example:</p> <pre>rpm.undefine('zzz')</pre> <p><b>vercmp(</b><i>V1</i>, <i>V2</i><b>)</b></p>
<p>Perform RPM version comparison on argument strings. Returns -1, 0 or 1 if <i>V1</i> is smaller, equal or larger than <i>V2</i>. See <b>rpm-version</b>(7).</p><p>Note: in RPM &lt; 4.16 this operated on version segments only, which does not produce correct results on full <i>EVR</i> strings.</p>
<p>Example:</p> <pre>rpm.vercmp('1.2-1', '2.0-1')</pre> <p><b>ver(</b><i>EVR</i><b>)</b>, <b>ver(</b><i>E</i>, <i>V</i>, <i>R</i><b>)</b></p>
<p>Create RPM version object. This takes either an <i>EVR</i> string which is parsed to it's components, or epoch, version and release in separate arguments (which can be either strings or numbers). The object has three attributes: <b>e</b> for epoch, <b>v</b> for version and <b>r</b> for release, can be printed in it's EVR form and supports native comparison in Lua.</p><p>Added: 4.17.0</p>
<p>Example:</p> <pre>v1 = rpm.ver('5:1.0-2)
v2 = rpm.ver(3, '5a', 1)
if v1 &lt; v2 then
   ...
end
if v1.e then
   ...
end</pre> <h3>posix extension</h3>
<p>Lua standard library offers fairly limited set of io operations. The <b>posix</b> extension greatly enhances what can be done from Lua.</p>
<p>The following functions are available in the <b>posix</b> namespace, ie to call them use <b>posix.function()</b>. This documentation concentrates on the Lua API conventions, for further information on the corresponding system calls refer to the system manual, eg <b><a href="/docs/linux/man/3-access/">access</a></b>(3) for <b>posix.access()</b>.</p>
<p><b>access(</b><i>PATH</i> [, <i>MODE</i>]<b>)</b></p>
<p>Test accessibility of file/directory <i>PATH</i>. See <b><a href="/docs/linux/man/3-access/">access</a></b>(3). If <i>MODE</i> is omitted then existence is tested, otherwise it is a combination of the following tests:</p><ul> <li><b>r</b>: readable</li> <li><b>w</b>: writable</li> <li><b>x</b>: executable</li> <li><b>f</b>: exists</li>
</ul>
<p>Example:</p> <pre>if posix.access('/bin/rpm', 'x') then
    ...
end</pre> <p><b>chdir(</b><i>PATH</i><b>)</b></p>
<p>Change current working directory to <i>PATH</i>. See <b>chdir</b>(1).</p><p>Example:</p> <pre>posix.chdir('/tmp')</pre> <p><b>chmod(</b><i>PATH</i>, <i>MODE</i><b>)</b></p>
<p>Change file/directory mode. Mode can be either an octal number as for <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2) system call, or a string presentation similar to <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1).</p><p>Example:</p> <pre>posix.chmod('aa', 600)
posix.chmod('bb', 'rw-')
posix.chmod('cc', 'u+x')</pre> <p><b>chown(</b><i>PATH</i>, <i>USER</i>, <i>GROUP</i><b>)</b></p>
<p>Change file/directory owner/group of <i>PATH</i>. The <i>USER</i> and <i>GROUP</i> arguments may be either numeric id values or user/groupnames. See <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2) and <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1).</p><p>Note: This is a privileged operation.</p>
<p>Example:</p> <pre>posix.chown('aa', 0, 0)
posix.chown('bb', 'nobody', 'nobody')</pre> <p><b>ctermid()</b></p>
<p>Get controlling terminal name. See <b><a href="/docs/linux/man/3-ctermid/">ctermid</a></b>(3).</p><p>Example:</p> <pre>print(posix.ctermid())</pre> <p><b>dir(</b>[<i>PATH</i>]<b>)</b></p>
<p>Get directory contents - like <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3). If <i>PATH</i> is omitted, current directory is used.</p><p>Example:</p> <pre>for i,p in pairs(posix.dir('/')) do
    print(p..'n')
end</pre> <p><b>errno()</b></p>
<p>Get <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3) message and the corresponding number for current <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).</p><p>Example:</p> <pre>f = '/zzz'
if not posix.chmod(f, 100) then
    s, n = posix.errno()
    print(f, s)
end</pre> <p><b>exec(</b><i>PATH</i> [, <i>ARGS</i>...]<b>)</b> (OBSOLETE)</p>
<p>Execute a program. This may only be performed after posix.fork().</p><p>This function is obsolete and only available for RPM v4 packages for backwards compatibility. Use <b>rpm.spawn()</b> or <b>rpm.execute()</b> instead.</p> <p><b>files(</b>[<i>PATH</i>]<b>)</b></p>
<p>Iterate over directory contents. If path is omitted, current directory is used.</p><p>Example:</p> <pre>for f in posix.files('/') do
    print(f..'n')
end</pre> <p><b>fork()</b> (OBSOLETE)</p>
<p>Fork a new process. See <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2).</p><p>This function is obsolete and only available for RPM v4 packages for backwards compatibility. Use <b>rpm.spawn()</b> or <b>rpm.execute()</b> instead.</p>
<p>Example:</p> <pre>pid = posix.fork()
if pid == 0 then
    posix.exec('/foo/bar')
elseif pid &gt; 0 then
    posix.wait(pid)
end</pre> <p><b>getcwd()</b></p>
<p>Get current directory. See <b><a href="/docs/linux/man/3-getcwd/">getcwd</a></b>(3).</p><p>Example:</p> <pre>if posix.getcwd() ~= '/' then
    ...
endif</pre> <p><b>getenv(</b><i>NAME</i><b>)</b></p>
<p>Get an environment variable. See <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3).</p><p>Example:</p> <pre>if posix.getenv('HOME') ~= posix.getcwd() then
    print('not at home')
end</pre> <p><b>getgroup(</b><i>GROUP</i><b>)</b></p>
<p>Get <b><a href="/docs/linux/man/5-group/">group</a></b>(5) information for a group. <i>GROUP</i> may be either a numeric id or group name. If omitted, current group is used. Returns a table with fields <b>name</b> and <b>gid</b> set to group name and id respectively, and indexes from 1 onwards specifying group members.</p><p>Example:</p> <pre>print(posix.getgroup('wheel').gid)</pre> <p><b>getlogin()</b></p>
<p>Get login name. See <b><a href="/docs/linux/man/3-getlogin/">getlogin</a></b>(3).</p><p>Example:</p> <pre>n = posix.getlogin()</pre> <p><b>getpasswd</b>([<i>USER</i> [, <i>SELECTOR</i>]]<b>)</b></p>
<p>Get <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) information for a user account. <i>USER</i> may be either a numeric id or username. If omitted, current user is used. The optional <i>SELECTOR</i> argument may be one of:</p><ul> <li><b>name</b></li> <li><b>uid</b></li> <li><b>gid</b></li> <li><b>dir</b></li> <li><b>shell</b></li> <li><b>gecos</b></li> <li><b>passwd</b></li>
</ul>
<p>If omitted, a table with all these fields is returned.</p>
<p>Example:</p> <pre>pw = posix.getpasswd(posix.getlogin(), 'shell')|</pre> <p><b>getprocessid(</b>[<i>SELECTOR</i>]<b>)</b></p>
<p>Get information about current process. The optional <i>SELECTOR</i> argument may be one of</p><ul> <li><b>egid</b>: effective group id</li> <li><b>euid</b>: effective user id</li> <li><b>gid</b>: group id</li> <li><b>uid</b>: user id</li> <li><b>pgrp</b>: parent group id</li> <li><b>pid</b>: process id</li> <li><b>ppid</b>: parent pid</li>
</ul>
<p>If omitted, a table with all these fields is returned.</p>
<p>Example:</p> <pre>if posix.getprocessid('pid') == 1 then
    ...
end</pre> <p><b>kill(</b><i>PID</i> [, <i>SIGNAL</i>]<b>)</b></p>
<p>Send a <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7) to a process. <i>SIGNAL</i> must be a numeric value, eg. <b>9</b> for <b>SIGKILL</b>. If omitted, <b>SIGTERM</b> is used. See also <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2).</p><p>Example:</p> <pre>posix.kill(posix.getprocessid('pid'))</pre> <p><b>link(</b><i>OLDPATH</i>, <i>NEWPATH</i><b>)</b></p>
<p>Create a new name at <i>NEWPATH</i> for a file at <i>OLDPATH</i>, aka hard link. See also <b><a href="/docs/linux/man/2-link/">link</a></b>(2).</p><p>Example:</p> <pre>f = rpm.open('aaa', 'w')
posix.link('aaa', 'bbb')</pre> <p><b>mkdir(</b><i>PATH</i><b>)</b></p>
<p>Create a new directory at <i>PATH</i>. See also <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2).</p><p>Example:</p> <pre>posix.mkdir('/tmp')</pre> <p><b>mkfifo(</b><i>PATH</i><b>)</b></p>
<p>Create a FIFO aka named pipe at <i>PATH</i>. See also <b><a href="/docs/linux/man/2-mkfifo/">mkfifo</a></b>(2).</p><p>Example:</p> <pre>posix.mkfifo('/tmp/badplace')</pre> <p><b>pathconf(</b><i>PATH</i> [, <i>SELECTOR</i>]<b>)</b></p>
<p>Get <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3) information for <i>PATH</i>. The optional <i>SELECTOR</i> may be one of</p><ul> <li><b>link_max</b></li> <li><b>max_canon</b></li> <li><b>max_input</b></li> <li><b>name_max</b></li> <li><b>path_max</b></li> <li><b>pipe_buf</b></li> <li><b>chown_restricted</b></li> <li><b>no_trunc</b></li> <li><b>vdisable</b>.</li>
</ul>
<p>If omitted, a table with all these fields is returned.</p>
<p>Example:</p> <pre>posix.pathconf('/', 'path_max')</pre> <p><b>putenv(</b><i>STRING</i><b>)</b></p>
<p>Change or add an environment variable. See also <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3).</p><p>Example:</p> <pre>posix.putenv('HOME=/me')</pre> <p><b>readlink(</b><i>PATH</i><b>)</b></p>
<p>Read value of the symbolic link at <i>PATH</i>. See also <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2).</p><p>Example:</p> <pre>posix.mkdir('aaa')
posix.symlink('aaa', 'bbb')
print(posix.readlink('bbb'))</pre> <p><b>rmdir(</b><i>PATH</i><b>)</b></p>
<p>Remove a directory <i>PATH</i>. See also <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2).</p><p>Example:</p> <pre>posix.rmdir('/tmp')</pre> <p><b>setgid(</b><i>GROUP</i><b>)</b></p>
<p>Set group identity. <i>GROUP</i> may be specified either as a numeric id or group name. See also <b><a href="/docs/linux/man/2-setgid/">setgid</a></b>(2).</p><p>Note: This is a privileged operation.</p> <p><b>setuid(</b><i>USER</i><b>)</b></p>
<p>Set user identity. <i>USER</i> may be specified either as a numeric id or username. See also <b><a href="/docs/linux/man/2-setuid/">setuid</a></b>(2).</p><p>Note: This is a privileged operation.</p>
<p>Example:</p> <pre>posix.setuid('nobody')</pre> <p><b>sleep(</b><i>SECONDS</i><b>)</b></p>
<p>Sleep for the duration of <i>SECONDS</i>. See also <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3).</p><p>Example:</p> <pre>posix.sleep(5)</pre> <p><b>stat(</b><i>PATH</i> [, <i>SELECTOR</i>]<b>)</b></p>
<p>Get file <b><a href="/docs/linux/man/3-stat/">stat</a></b>(3) information about a file at <i>PATH</i>. The optional <i>SELECTOR</i> may be one of</p><ul> <li><b>mode</b></li> <li><b>ino</b></li> <li><b>dev</b></li> <li><b>nlink</b></li> <li><b>uid</b></li> <li><b>gid</b></li> <li><b>size</b></li> <li><b>atime</b></li> <li><b>mtime</b></li> <li><b>ctime</b></li> <li><b>type</b>.</li>
</ul>
<p>If omitted, a table with all these fields is returned.</p>
<p>Example:</p> <pre>print(posix.stat('/tmp', 'mode'))|
s1 = posix.stat('f1')
s2 = posix.stat('f2')
if s1.ino == s2.ino and s1.dev == s2.dev then
    ...
end</pre> <p><b>symlink(</b><i>OLDPATH</i>, <i>NEWPATH</i><b>)</b></p>
<p>Create a symbolic link at <i>NEWPATH</i> to <i>OLDPATH</i>. See also <b><a href="/docs/linux/man/2-symlink/">symlink</a></b>(2).</p><p>Example:</p> <pre>posix.mkdir('aaa')
posix.symlink('aaa', 'bbb')</pre> <p><b>sysconf(</b>[<i>SELECTOR</i>]<b>)</b></p>
<p>Get <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3) information. The optional <i>SELECTOR</i> argument may be one of:</p><ul> <li><b>arg_max</b></li> <li><b>child_max</b></li> <li><b>clk_tck</b></li> <li><b>ngroups_max</b></li> <li><b>stream_max</b></li> <li><b>tzname_max</b></li> <li><b>open_max</b></li> <li><b>job_control</b></li> <li><b>saved_ids</b></li> <li><b>version</b>.</li>
</ul>
<p>If omitted, a table with all these fields is returned.</p>
<p>Example:</p> <pre>posix.sysconf('open_max')|</pre> <p><b>times(</b>[<i>SELECTOR</i>]<b>)</b></p>
<p>Get process and waited-for child process <b><a href="/docs/linux/man/2-times/">times</a></b>(2). The optional <i>SELECTOR</i> argument may be one of</p><ul> <li><b>utime</b></li> <li><b>stime</b></li> <li><b>cutime</b></li> <li><b>cstime</b></li> <li><b>elapsed</b></li>
</ul>
<p>If omitted, a table with all these fields is returned.</p>
<p>Example:</p> <pre>t = posix.times()
print(t.utime, t.stime)</pre> <p><b>ttyname(</b>[<i>FD</i>]<b>)</b></p>
<p>Get name of a terminal associated with file descriptor <i>FD</i>. If <i>FD</i> is omitted, <b>0</b> (aka standard input) is used. See <b><a href="/docs/linux/man/3-ttyname/">ttyname</a></b>(3).</p><p>Example:</p> <pre>if not posix.ttyname() then
    ...
endif</pre> <p><b>umask(</b>[<i>MODE</i>]<b>)</b></p>
<p>Get or set process <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2). <i>MODE</i> may be specified as an octal number or mode string similarly to <b>posix.chmod()</b>.</p><p>Example:</p> <pre>print(posix.umask())
posix.umask(222)
posix.umask('ug-w')
posix.umask('rw-rw-r--')</pre> <p><b>uname(</b><i>FORMAT</i><b>)</b></p>
<p>Get <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2) information about the current system. The following format directives are supported:</p>
<ul> <li><b>%m</b>: Name of the hardware type</li> <li><b>%n</b>: Name of this node</li> <li><b>%r</b>: Current release level of this implementation</li> <li><b>%s</b>: Name of this operation system</li> <li><b>%v</b>: Current version level of this implementation</li>
</ul>
<p>Example:</p> <pre>print(posix.uname('%s %r'))</pre> <p><b>utime(</b><i>PATH</i> [, <i>MTIME</i> [, <i>CTIME</i>]]<b>)</b></p>
<p>Change last access and modification times. mtime and ctime are expressed seconds since epoch. See <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2).</p><p>If <i>MTIME</i> or <i>CTIME</i> are omitted, current time is used, similar to <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1).</p>
<p>Example:</p> <pre>posix.mkdir('aaa')
posix.utime('aaa', 0, 0)</pre> <p><b>wait(</b>[<i>PID</i>]<b>)</b> (DEPRECATED)</p>
<p>Wait for a child process. If <i>PID</i> is specified wait for that particular child. See also <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2).</p><p>This function is obsolete and only available for RPM v4 packages for backwards compatibility. Use <b>rpm.spawn()</b> or <b>rpm.execute()</b> instead.</p>
<p>Example:</p> <pre>pid = posix.fork()
if pid == 0 then
    posix.exec('/bin/ls'))
elseif pid &gt; 0 then
    posix.wait(pid)
end</pre> <p><b>setenv(</b><i>NAME</i>, <i>VALUE</i> [, <i>OVERWRITE</i>]<b>)</b></p>
<p>Change or add environment variable <i>NAME</i>. The optional <i>OVERWRITE</i> is a boolean which defines behavior when a variable by the same name already exists. See also <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3).</p><p>Example:</p> <pre>posix.setenv('HOME', '/me', true)</pre> <p><b>unsetenv(</b><i>NAME</i><b>)</b></p>
<p>Remove a variable <i>NAME</i> from environment. See also <b><a href="/docs/linux/man/3-unsetenv/">unsetenv</a></b>(3).</p><p>Example:</p> <pre>posix.unsetenv('HOME')</pre> <h2>EXTENDING AND CUSTOMIZING</h2>
<p>On initialization, RPM executes a global <i>init.lua</i> Lua initialization script from the directory <b>%getconfdir</b> expands to, typically <i>/usr/lib/rpm/init.lua</i>. This can be used to customize the rpm Lua environment without recompiling RPM.</p>
<p>For the embedded Lua interpreter, module's loaded with <b>require</b> are primarily searched from <b>%{getconfdir}/lua/</b>. <b>%_rpmluadir</b> is a shorthand for this path.</p> <h2>SEE ALSO</h2>
<p><b>rpm-macros</b>(7) <b>rpm-payloadflags</b>(7) <b><a href="/docs/linux/man/1-rpmlua/">rpmlua</a></b>(1) <b>rpm-version</b>(7)</p>
<p><b>https://www.lua.org/</b></p>
