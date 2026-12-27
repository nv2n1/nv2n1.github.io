---
title: "zfs-program(8)"
name: "zfs-program"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-program/"
description: "zfs-program – execute ZFS channel programs"
---

<p><code>zfs-program</code> – execute ZFS channel programs</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>program</code> [<code>-jn</code>] [<code>-t</code> <var>instruction-limit</var>] [<code>-m</code> <var>memory-limit</var>] <var>pool</var> <var>script</var> [<var>script arguments</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The ZFS channel program interface allows ZFS administrative operations to be run programmatically as a Lua script. The entire script is executed atomically, with no other administrative operations taking effect concurrently. A library of ZFS calls is made available to channel program scripts. Channel programs may only be run with root privileges.</p>
<p>A modified version of the Lua 5.2 interpreter is used to run channel program scripts. The Lua 5.2 manual can be found at <a href="http://www.lua.org/manual/5.2/">http://www.lua.org/manual/5.2/</a></p>
<p>The channel program given by <var>script</var> will be run on <var>pool</var>, and any attempts to access or modify other pools will cause an error.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-j</code>, <code>--json</code></dt> 
<dd>Display channel program output in JSON format. When this flag is specified and standard output is empty - channel program encountered an error. The details of such an error will be printed to standard error in plain text.</dd> 
<dt><code>-n</code></dt> 
<dd>Executes a read-only channel program, which runs faster. The program cannot change on-disk state by calling functions from the zfs.sync submodule. The program can be used to gather information such as properties and determining if changes would succeed (zfs.check.*). Without this flag, all pending changes must be synced to disk before a channel program can complete.</dd> 
<dt><code>-t</code> <var>instruction-limit</var></dt> 
<dd>Limit the number of Lua instructions to execute. If a channel program executes more than the specified number of instructions, it will be stopped and an error will be returned. The default limit is 10 million instructions, and it can be set to a maximum of 100 million instructions.</dd> 
<dt><code>-m</code> <var>memory-limit</var></dt> 
<dd>Memory limit, in bytes. If a channel program attempts to allocate more memory than the given limit, it will be stopped and an error returned. The default memory limit is 10 MiB, and can be set to a maximum of 100 MiB.</dd>
</dl>
<p>All remaining argument strings will be passed directly to the Lua script as described in the LUA INTERFACE section below.</p> <h2>LUA INTERFACE</h2>
<p>A channel program can be invoked either from the command line, or via a library call to <code>lzc_channel_program</code>().</p> <h3>Arguments</h3>
<p>Arguments passed to the channel program are converted to a Lua table. If invoked from the command line, extra arguments to the Lua script will be accessible as an array stored in the argument table with the key 'argv':</p> <pre>args = ...
argv = args[&quot;argv&quot;]
-- argv == {1=&quot;arg1&quot;, 2=&quot;arg2&quot;, ...}</pre> <p>If invoked from the libzfs interface, an arbitrary argument list can be passed to the channel program, which is accessible via the same &quot;<code>...</code>&quot; syntax in Lua:</p> <pre>args = ...
-- args == {&quot;foo&quot;=&quot;bar&quot;, &quot;baz&quot;={...}, ...}</pre> <p>Note that because Lua arrays are 1-indexed, arrays passed to Lua from the libzfs interface will have their indices incremented by 1. That is, the element in <var>arr[0]</var> in a C array passed to a channel program will be stored in <var>arr[1]</var> when accessed from Lua.</p> <h3>Return Values</h3>
<p>Lua return statements take the form:</p>
<p><code>return ret0, ret1, ret2, ...</code></p>
<p>Return statements returning multiple values are permitted internally in a channel program script, but attempting to return more than one value from the top level of the channel program is not permitted and will throw an error. However, tables containing multiple values can still be returned. If invoked from the command line, a return statement:</p> <pre>a = {foo=&quot;bar&quot;, baz=2}
return a</pre> <p>Will be output formatted as:</p> <pre>Channel program fully executed with return value:
    return:
        baz: 2
        foo: 'bar'</pre> <h3>Fatal Errors</h3>
<p>If the channel program encounters a fatal error while running, a non-zero exit status will be returned. If more information about the error is available, a singleton list will be returned detailing the error:</p>
<p><code>error: &quot;error string, including Lua stack trace&quot;</code></p>
<p>If a fatal error is returned, the channel program may have not executed at all, may have partially executed, or may have fully executed but failed to pass a return value back to userland.</p>
<p>If the channel program exhausts an instruction or memory limit, a fatal error will be generated and the program will be stopped, leaving the program partially executed. No attempt is made to reverse or undo any operations already performed. Note that because both the instruction count and amount of memory used by a channel program are deterministic when run against the same inputs and filesystem state, as long as a channel program has run successfully once, you can guarantee that it will finish successfully against a similar size system.</p>
<p>If a channel program attempts to return too large a value, the program will fully execute but exit with a nonzero status code and no return value.</p>
<p><i>Note</i>: ZFS API functions do not generate Fatal Errors when correctly invoked, they return an error code and the channel program continues executing. See the ZFS API section below for function-specific details on error return codes.</p> <h3>Lua to C Value Conversion</h3>
<p>When invoking a channel program via the libzfs interface, it is necessary to translate arguments and return values from Lua values to their C equivalents, and vice-versa.</p>
<p>There is a correspondence between nvlist values in C and Lua tables. A Lua table which is returned from the channel program will be recursively converted to an nvlist, with table values converted to their natural equivalents:</p>
<table> <tr> <td style="text-align: center;"></td> <td>string</td> <td style="text-align: center;">-&gt;</td> <td>string</td> </tr> <tr> <td style="text-align: center;"></td> <td>number</td> <td style="text-align: center;">-&gt;</td> <td>int64</td> </tr> <tr> <td style="text-align: center;"></td> <td>boolean</td> <td style="text-align: center;">-&gt;</td> <td>boolean_value</td> </tr> <tr> <td style="text-align: center;"></td> <td>nil</td> <td style="text-align: center;">-&gt;</td> <td>boolean (no value)</td> </tr> <tr> <td style="text-align: center;"></td> <td>table</td> <td style="text-align: center;">-&gt;</td> <td>nvlist</td> </tr>
</table>
<p>Likewise, table keys are replaced by string equivalents as follows:</p>
<table> <tr> <td style="text-align: center;"></td> <td>string</td> <td style="text-align: center;">-&gt;</td> <td>no change</td> </tr> <tr> <td style="text-align: center;"></td> <td>number</td> <td style="text-align: center;">-&gt;</td> <td>signed decimal string (&quot;%lld&quot;)</td> </tr> <tr> <td style="text-align: center;"></td> <td>boolean</td> <td style="text-align: center;">-&gt;</td> <td>&quot;true&quot; | &quot;false&quot;</td> </tr>
</table>
<p>Any collision of table key strings (for example, the string &quot;true&quot; and a true boolean value) will cause a fatal error.</p>
<p>Lua numbers are represented internally as signed 64-bit integers.</p> <h2>LUA STANDARD LIBRARY</h2>
<p>The following Lua built-in base library functions are available:</p>
<table> <tr> <td style="text-align: center;"></td> <td>assert</td> <td>rawlen</td> <td>collectgarbage</td> <td>rawget</td> </tr> <tr> <td style="text-align: center;"></td> <td>error</td> <td>rawset</td> <td>getmetatable</td> <td>select</td> </tr> <tr> <td style="text-align: center;"></td> <td>ipairs</td> <td>setmetatable</td> <td>next</td> <td>tonumber</td> </tr> <tr> <td style="text-align: center;"></td> <td>pairs</td> <td>tostring</td> <td>rawequal</td> <td>type</td> </tr>
</table>
<p>All functions in the <i>coroutine</i>, <i>string</i>, and <i>table</i> built-in submodules are also available. A complete list and documentation of these modules is available in the Lua manual.</p>
<p>The following functions base library functions have been disabled and are not available for use in channel programs:</p>
<table> <tr> <td style="text-align: center;"></td> <td>dofile</td> <td>loadfile</td> <td>load</td> <td>pcall</td> <td>print</td> <td>xpcall</td> </tr>
</table> <h2>ZFS API</h2> <h3>Function Arguments</h3>
<p>Each API function takes a fixed set of required positional arguments and optional keyword arguments. For example, the destroy function takes a single positional string argument (the name of the dataset to destroy) and an optional &quot;defer&quot; keyword boolean argument. When using parentheses to specify the arguments to a Lua function, only positional arguments can be used:</p>
<p><code><b>zfs.sync.destroy</b>(&quot;rpool@snap&quot;)</code></p>
<p>To use keyword arguments, functions must be called with a single argument that is a Lua table containing entries mapping integers to positional arguments and strings to keyword arguments:</p>
<p><code><b>zfs.sync.destroy</b>({1=&quot;rpool@snap&quot;, defer=true})</code></p>
<p>The Lua language allows curly braces to be used in place of parenthesis as syntactic sugar for this calling convention:</p>
<p><code><b>zfs.sync.snapshot</b>{&quot;rpool@snap&quot;, defer=true}</code></p> <h3>Function Return Values</h3>
<p>If an API function succeeds, it returns 0. If it fails, it returns an error code and the channel program continues executing. API functions do not generate Fatal Errors except in the case of an unrecoverable internal file system error.</p>
<p>In addition to returning an error code, some functions also return extra details describing what caused the error. This extra description is given as a second return value, and will always be a Lua table, or Nil if no error details were returned. Different keys will exist in the error details table depending on the function and error case. Any such function may be called expecting a single return value:</p>
<p><code>errno = <b>zfs.sync.promote</b>(dataset)</code></p>
<p>Or, the error details can be retrieved:</p> <pre>errno, details = <b>zfs.sync.promote</b>(dataset)
if (errno == EEXIST) then
    assert(details ~= Nil)
    list_of_conflicting_snapshots = details
end</pre> <p>The following global aliases for API function error return codes are defined for use in channel programs:</p>
<table> <tr> <td style="text-align: center;"></td> <td>EPERM</td> <td>ECHILD</td> <td>ENODEV</td> <td>ENOSPC</td> <td>ENOENT</td> <td>EAGAIN</td> <td>ENOTDIR</td> </tr> <tr> <td style="text-align: center;"></td> <td>ESPIPE</td> <td>ESRCH</td> <td>ENOMEM</td> <td>EISDIR</td> <td>EROFS</td> <td>EINTR</td> <td>EACCES</td> </tr> <tr> <td style="text-align: center;"></td> <td>EINVAL</td> <td>EMLINK</td> <td>EIO</td> <td>EFAULT</td> <td>ENFILE</td> <td>EPIPE</td> <td>ENXIO</td> </tr> <tr> <td style="text-align: center;"></td> <td>ENOTBLK</td> <td>EMFILE</td> <td>EDOM</td> <td>E2BIG</td> <td>EBUSY</td> <td>ENOTTY</td> <td>ERANGE</td> </tr> <tr> <td style="text-align: center;"></td> <td>ENOEXEC</td> <td>EEXIST</td> <td>ETXTBSY</td> <td>EDQUOT</td> <td>EBADF</td> <td>EXDEV</td> <td>EFBIG</td> </tr>
</table> <h3>API Functions</h3>
<p>For detailed descriptions of the exact behavior of any ZFS administrative operations, see the main zfs(8) manual page.</p>
<dl> 
<dt><code>zfs.debug</code>(<var>msg</var>)</dt> 
<dd>Record a debug message in the zfs_dbgmsg log. A log of these messages can be printed via mdb's &quot;::zfs_dbgmsg&quot; command, or can be monitored live by running <p><code>dtrace -n 'zfs-dbgmsg{trace(stringof(arg0))}'</code></p>  <dl> 
<dt><var>msg</var> (string)</dt> 
<dd>Debug message to be printed.</dd> </dl> </dd> 
<dt><code>zfs.exists</code>(<var>dataset</var>)</dt> 
<dd>Returns true if the given dataset exists, or false if it doesn't. A fatal error will be thrown if the dataset is not in the target pool. That is, in a channel program running on rpool, <b>zfs.exists</b>(&quot;rpool/nonexistent_fs&quot;) returns false, but <b>zfs.exists</b>(&quot;somepool/fs_that_may_exist&quot;) will error.  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Dataset to check for existence. Must be in the target pool.</dd> </dl> </dd> 
<dt><code>zfs.get_prop</code>(<var>dataset</var>, <var>property</var>)</dt> 
<dd>Returns two values. First, a string, number or table containing the property value for the given dataset. Second, a string containing the source of the property (i.e. the name of the dataset in which it was set or nil if it is readonly). Throws a Lua error if the dataset is invalid or the property doesn't exist. Note that Lua only supports int64 number types whereas ZFS number properties are uint64. This means very large values (like GUIDs) may wrap around and appear negative.  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Filesystem or snapshot path to retrieve properties from.</dd> 
<dt><var>property</var> (string)</dt> 
<dd>Name of property to retrieve. All filesystem, snapshot and volume properties are supported except for <b>mounted</b> and <b>iscsioptions</b>. Also supports the <b>written@</b><var>snap</var> and <b>written#</b><var>bookmark</var> properties and the ⟨<b>user</b>|<b>group</b>⟩⟨<b>quota</b>|<b>used</b>⟩<b>@</b><var>id</var> properties, though the id must be in numeric form.</dd> </dl> </dd>
</dl>
<dl> 
<dt><b>zfs.sync submodule</b></dt> 
<dd>The sync submodule contains functions that modify the on-disk state. They are executed in &quot;syncing context&quot;. <p>The available sync submodule functions are as follows:</p> <dl> 
<dt><code>zfs.sync.clone</code>(<var>snapshot</var>, <var>newdataset</var>)</dt> 
<dd>Create a new filesystem from a snapshot. Returns 0 if the filesystem was successfully created, and a nonzero error code otherwise. <p>Note: Due to general limitations in channel programs, a filesystem created this way will not be mounted, regardless of the value of the <b>mountpoint</b> and <b>canmount</b> properties. This limitation may be removed in the future, so it is recommended that you set <b>mountpoint</b>=<b>none</b> or <b>canmount</b>=<b>off</b> or <b>noauto</b> to avoid surprises.</p>  <dl> 
<dt><var>snapshot</var> (string)</dt> 
<dd>Name of the source snapshot to clone.</dd> 
<dt><var>newdataset</var> (string)</dt> 
<dd>Name of the target dataset to create.</dd> </dl> </dd> 
<dt><b>zfs.sync.destroy</b>(<var>dataset</var>, [<var>defer</var>=<b>true</b>|<b>false</b>])</dt> 
<dd>Destroy the given dataset. Returns 0 on successful destroy, or a nonzero error code if the dataset could not be destroyed (for example, if the dataset has any active children or clones).  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Filesystem or snapshot to be destroyed.</dd> 
<dt>[<var>defer</var> (boolean)]</dt> 
<dd>Valid only for destroying snapshots. If set to true, and the snapshot has holds or clones, allows the snapshot to be marked for deferred deletion rather than failing.</dd> </dl> </dd> 
<dt><code>zfs.sync.inherit</code>(<var>dataset</var>, <var>property</var>)</dt> 
<dd>Clears the specified property in the given dataset, causing it to be inherited from an ancestor, or restored to the default if no ancestor property is set. The <code>zfs</code> <code>inherit</code> <code>-S</code> option has not been implemented. Returns 0 on success, or a nonzero error code if the property could not be cleared.  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Filesystem or snapshot containing the property to clear.</dd> 
<dt><var>property</var> (string)</dt> 
<dd>The property to clear. Allowed properties are the same as those for the <code>zfs</code> <code>inherit</code> command.</dd> </dl> </dd> 
<dt><code>zfs.sync.promote</code>(<var>dataset</var>)</dt> 
<dd>Promote the given clone to a filesystem. Returns 0 on successful promotion, or a nonzero error code otherwise. If EEXIST is returned, the second return value will be an array of the clone's snapshots whose names collide with snapshots of the parent filesystem.  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Clone to be promoted.</dd> </dl> </dd> 
<dt><code>zfs.sync.rollback</code>(<var>filesystem</var>)</dt> 
<dd>Rollback to the previous snapshot for a dataset. Returns 0 on successful rollback, or a nonzero error code otherwise. Rollbacks can be performed on filesystems or zvols, but not on snapshots or mounted datasets. EBUSY is returned in the case where the filesystem is mounted.  <dl> 
<dt><var>filesystem</var> (string)</dt> 
<dd>Filesystem to rollback.</dd> </dl> </dd> 
<dt><code>zfs.sync.set_prop</code>(<var>dataset</var>, <var>property</var>, <var>value</var>)</dt> 
<dd>Sets the given property on a dataset. Currently only user properties are supported. Returns 0 if the property was set, or a nonzero error code otherwise.  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>The dataset where the property will be set.</dd> 
<dt><var>property</var> (string)</dt> 
<dd>The property to set.</dd> 
<dt><var>value</var> (string)</dt> 
<dd>The value of the property to be set.</dd> </dl> </dd> 
<dt><code>zfs.sync.snapshot</code>(<var>dataset</var>)</dt> 
<dd>Create a snapshot of a filesystem. Returns 0 if the snapshot was successfully created, and a nonzero error code otherwise. <p>Note: Taking a snapshot will fail on any pool older than legacy version 27. To enable taking snapshots from ZCP scripts, the pool must be upgraded.</p>  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Name of snapshot to create.</dd> </dl> </dd> 
<dt><code>zfs.sync.rename_snapshot</code>(<var>dataset</var>, <var>oldsnapname</var>, <var>newsnapname</var>)</dt> 
<dd>Rename a snapshot of a filesystem or a volume. Returns 0 if the snapshot was successfully renamed, and a nonzero error code otherwise.  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Name of the snapshot's parent dataset.</dd> 
<dt><var>oldsnapname</var> (string)</dt> 
<dd>Original name of the snapshot.</dd> 
<dt><var>newsnapname</var> (string)</dt> 
<dd>New name of the snapshot.</dd> </dl> </dd> 
<dt><code>zfs.sync.bookmark</code>(<var>source</var>, <var>newbookmark</var>)</dt> 
<dd>Create a bookmark of an existing source snapshot or bookmark. Returns 0 if the new bookmark was successfully created, and a nonzero error code otherwise. <p>Note: Bookmarking requires the corresponding pool feature to be enabled.</p>  <dl> 
<dt><var>source</var> (string)</dt> 
<dd>Full name of the existing snapshot or bookmark.</dd> 
<dt><var>newbookmark</var> (string)</dt> 
<dd>Full name of the new bookmark.</dd> </dl> </dd> </dl> </dd> 
<dt><b>zfs.check submodule</b></dt> 
<dd>For each function in the <b>zfs.sync</b> submodule, there is a corresponding <b>zfs.check</b> function which performs a &quot;dry run&quot; of the same operation. Each takes the same arguments as its <b>zfs.sync</b> counterpart and returns 0 if the operation would succeed, or a non-zero error code if it would fail, along with any other error details. That is, each has the same behavior as the corresponding sync function except for actually executing the requested change. For example, <code>zfs.check.destroy</code>(<var>&quot;fs&quot;</var>) returns 0 if <code>zfs.sync.destroy</code>(<var>&quot;fs&quot;</var>) would successfully destroy the dataset. <p>The available <b>zfs.check</b> functions are:</p> <dl> 
<dt><code>zfs.check.clone</code>(<var>snapshot</var>, <var>newdataset</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>zfs.check.destroy</b>(<var>dataset</var>, [<var>defer</var>=<b>true</b>|<b>false</b>])</dt> <dd style="width: auto;"> </dd> 
<dt><code>zfs.check.promote</code>(<var>dataset</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><code>zfs.check.rollback</code>(<var>filesystem</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><code>zfs.check.set_property</code>(<var>dataset</var>, <var>property</var>, <var>value</var>)</dt> <dd style="width: auto;"> </dd> 
<dt><code>zfs.check.snapshot</code>(<var>dataset</var>)</dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><b>zfs.list submodule</b></dt> 
<dd>The zfs.list submodule provides functions for iterating over datasets and properties. Rather than returning tables, these functions act as Lua iterators, and are generally used as follows: <pre>for child in <code>zfs.list.children</code>(<var>&quot;rpool&quot;</var>) do
    ...
end</pre> <p>The available <b>zfs.list</b> functions are:</p> <dl> 
<dt><code>zfs.list.clones</code>(<var>snapshot</var>)</dt> 
<dd>Iterate through all clones of the given snapshot.  <dl> 
<dt><var>snapshot</var> (string)</dt> 
<dd>Must be a valid snapshot path in the current pool.</dd> </dl> </dd> 
<dt><code>zfs.list.snapshots</code>(<var>dataset</var>)</dt> 
<dd>Iterate through all snapshots of the given dataset. Each snapshot is returned as a string containing the full dataset name, e.g. &quot;pool/fs@snap&quot;.  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Must be a valid filesystem or volume.</dd> </dl> </dd> 
<dt><code>zfs.list.children</code>(<var>dataset</var>)</dt> 
<dd>Iterate through all direct children of the given dataset. Each child is returned as a string containing the full dataset name, e.g. &quot;pool/fs/child&quot;.  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Must be a valid filesystem or volume.</dd> </dl> </dd> 
<dt><code>zfs.list.bookmarks</code>(<var>dataset</var>)</dt> 
<dd>Iterate through all bookmarks of the given dataset. Each bookmark is returned as a string containing the full dataset name, e.g. &quot;pool/fs#bookmark&quot;.  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Must be a valid filesystem or volume.</dd> </dl> </dd> 
<dt><code>zfs.list.holds</code>(<var>snapshot</var>)</dt> 
<dd>Iterate through all user holds on the given snapshot. Each hold is returned as a pair of the hold's tag and the timestamp (in seconds since the epoch) at which it was created.  <dl> 
<dt><var>snapshot</var> (string)</dt> 
<dd>Must be a valid snapshot.</dd> </dl> </dd> 
<dt><code>zfs.list.properties</code>(<var>dataset</var>)</dt> 
<dd>An alias for zfs.list.user_properties (see relevant entry).  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Must be a valid filesystem, snapshot, or volume.</dd> </dl> </dd> 
<dt><code>zfs.list.user_properties</code>(<var>dataset</var>)</dt> 
<dd>Iterate through all user properties for the given dataset. For each step of the iteration, output the property name, its value, and its source. Throws a Lua error if the dataset is invalid.  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Must be a valid filesystem, snapshot, or volume.</dd> </dl> </dd> 
<dt><code>zfs.list.system_properties</code>(<var>dataset</var>)</dt> 
<dd>Returns an array of strings, the names of the valid system (non-user defined) properties for the given dataset. Throws a Lua error if the dataset is invalid.  <dl> 
<dt><var>dataset</var> (string)</dt> 
<dd>Must be a valid filesystem, snapshot or volume.</dd> </dl> </dd> </dl> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>The following channel program recursively destroys a filesystem and all its snapshots and children in a naive manner. Note that this does not involve any error handling or reporting.</p> <pre>function destroy_recursive(root)
    for child in zfs.list.children(root) do
        destroy_recursive(child)
    end
    for snap in zfs.list.snapshots(root) do
        zfs.sync.destroy(snap)
    end
    zfs.sync.destroy(root)
end
destroy_recursive(&quot;pool/somefs&quot;)</pre> <h3>Example 2</h3>
<p>A more verbose and robust version of the same channel program, which properly detects and reports errors, and also takes the dataset to destroy as a command line argument, would be as follows:</p> <pre>succeeded = {}
failed = {}

function destroy_recursive(root)
    for child in zfs.list.children(root) do
        destroy_recursive(child)
    end
    for snap in zfs.list.snapshots(root) do
        err = zfs.sync.destroy(snap)
        if (err ~= 0) then
            failed[snap] = err
        else
            succeeded[snap] = err
        end
    end
    err = zfs.sync.destroy(root)
    if (err ~= 0) then
        failed[root] = err
    else
        succeeded[root] = err
    end
end

args = ...
argv = args[&quot;argv&quot;]

destroy_recursive(argv[1])

results = {}
results[&quot;succeeded&quot;] = succeeded
results[&quot;failed&quot;] = failed
return results</pre> <h3>Example 3</h3>
<p>The following function performs a forced promote operation by attempting to promote the given clone and destroying any conflicting snapshots.</p> <pre>function force_promote(ds)
   errno, details = zfs.check.promote(ds)
   if (errno == EEXIST) then
       assert(details ~= Nil)
       for i, snap in ipairs(details) do
           zfs.sync.destroy(ds .. &quot;@&quot; .. snap)
       end
   elseif (errno ~= 0) then
       return errno
   end
   return zfs.sync.promote(ds)
end</pre>
