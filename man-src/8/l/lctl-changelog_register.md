---
title: "lctl-changelog_register(8)"
name: "lctl-changelog_register"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-changelog_register/"
description: "lctl-changelog_register – register changelog user for device"
---

<p>lctl-changelog_register – register changelog user for device</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl</code></td> <td><b>--device</b> <i>MDT_NAME</i> <b>changelog_register</b> [<b>--help</b>|<b>-h</b>] [<b>--mask</b>|<b>-m</b> <i>MASK</i>] [<b>--nameonly</b>|<b>-n</b>] [<b>--user</b>|<b>-u</b> <i>USERNAME</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command is used to register a new changelog user on selected device. New user may set specific <i>MASK</i> and/or specific unique <i>username</i>. Changelog entries will not be purged beyond any registered users' set point. See also <b>lfs</b> changelog_clear.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Output brief command usage help.</dd> 
<dt><b>-m</b>, <b>--mask</b><i></i><b><i>MASK</i></b></dt> 
<dd>Sets per-user changelog <i>MASK</i>. Mask is specified as set of keywords in form [+|-]<i>MASK1</i>[&lt;,|+|-&gt;<i>MASK2</i>...]. Masks are separated by comma or '+' to indicate a mask to be added and by '-' to indicate mask to be removed. If mask list is started with '+' or '-' then masks are relative to the default changelog mask, otherwise mask is absolute. Possible mask keywords are: <b>mark</b>, <b>creat</b>, <b>mkdir</b>, <b>hlink</b>, <b>slink</b>, <b>mknod</b>, <b>unlnk</b>, <b>rmdir</b>, <b>renme</b>, <b>rnmto</b>, <b>open</b>, <b>close</b>, <b>lyout</b>, <b>trunc</b>, <b>sattr</b>, <b>xattr</b>, <b>hsm</b>, <b>mtime</b>, <b>ctime</b>, <b>atime</b>, <b>migrt</b>, <b>flrw</b>, <b>resync</b>, <b>gxatr</b>, <b>nopen</b>. The default changelog mask consists of all masks excluding: ``atime, open, gxatr, nopen''. Both uppercase and lowercase are accepted for keywords.</dd> 
<dt><b>-n</b>, <b>--nameonly</b></dt> 
<dd>The output format modifier. If set then command outputs just changelog user name in format <i>ID</i>[-<i>USERNAME</i>]. Where <i>ID</i> stands for assigned changelog user <b>ID</b>.</dd> 
<dt><b>-u</b>, <b>--user</b><i></i><b><i>USERNAME</i></b></dt> 
<dd>Specific username assigment. Unique name can be assigned to a new changelog user. Name must start with a letter and consist of letters, digits, '-' and ´_' symbols with total length limited by 15 symbols.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Simple changelog user register on device <b>testfs-MDT0000</b>:</p> <pre><b># lctl --device testfs-MDT0000 changelog_register</b>
testfs-MDT0000: Registered changelog userid 'cl1'
</pre> <p>Register changelog user with specific name <b>testname</b>:</p> <pre><b># lctl --device testfs-MDT0000 changelog_register -u testname</b>
lustre-MDT0000: Registered changelog userid 'cl1-testname'
</pre> <p>Register changelog user with specific mask:</p> <pre><b># lctl --device testfs-MDT0000 changelog_register -m +open,atime,-hlink</b>
lustre-MDT0000: Registered changelog userid 'cl1'
</pre> <p>Register changelog user with terse output:</p> <pre><b># lctl --device testfs-MDT0000 changelog_register -n</b>
cl1
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl changelog_register</b> is a subcommand of <b>lctl</b>(8) and is distributed as part of the <b>lustre</b>(7) filesystem package since release 1.7.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-changelog_deregister</b>(8)</p>
