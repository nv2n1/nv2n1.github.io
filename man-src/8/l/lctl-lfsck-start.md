---
title: "lctl-lfsck-start(8)"
name: "lctl-lfsck-start"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-lfsck-start/"
description: "lctl-lfsck_start – start online Lustre File System Check"
---

<p>lctl-lfsck_start – start online Lustre File System Check</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl lfsck_start</code></td> <td>[<b>-M</b>|<b>--device</b> {<i>MDT</i>,<i>OST</i>}<i>_DEVICE</i>] [<b>-A</b>|<b>--all</b>] [<b>-c</b>|<b>--create-ostobj</b>[<b>on</b>|<b>off</b>]] [<b>-C</b>|<b>--create-mdtobj</b>[<b>on</b>|<b>off</b>]] [<b>-d</b>|<b>--delay-create-ostobj</b>[<b>on</b>|<b>off</b>]] [<b>-e</b>|<b>--error</b>continue<b>|</b>abort<b>]</b> [<b>-h</b>|<b>--help</b>] [<b>-n</b>|<b>--dryrun</b>[<b>on</b>|<b>off</b>]] [<b>-o</b>|<b>--orphan</b>] [<b>-r</b>|<b>--reset</b>] [<b>-s</b>|<b>--speed</b>SPEED_LIMIT<b>]</b> [<b>-t</b>|<b>--type</b> <i>LFSCK_TYPE</i>[,<i>LFSCK_TYPE</i>...]] [<b>-w</b>|<b>--window-size</b>SIZE<b>]</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Start LFSCK on the specified MDT or OST device with specified parameters.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-M</b>, <b>--device</b> {<b><i>MDT</i>,<i>OST</i>}<i>_DEVICE</i></b></dt> 
<dd>The MDT or OST device to start LFSCK/scrub on. If -M option is not specified, it will select the available Lustre device on current server automatically. But under the following cases you need to specify the device (see -M option) explicitly: if there are multiple devices on current server those belong to different Lustre filesystems, or if -A option is not specified and there are multiple devices on current server.</dd> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>Start LFSCK on all available devices in the system by single LFSCK command. Such LFSCK command can be executed on any MDT device in the system.</dd> 
<dt><b>-c</b>, <b>--create-ostobj</b> [<b>on</b>|<b>off</b>]</dt> 
<dd>Create the lost OST-object for dangling LOV EA: 'off' (default) or 'on'. Under default mode, when the LFSCK find some MDT-object with dangling reference, it will report the inconsistency but will not repair it. If 'on' is given, then LFSCK will re-create the missed OST-object.</dd> 
<dt><b>-C</b>, <b>--create-mdtobj</b> [<b>on</b>|<b>off</b>]</dt> 
<dd>Create the lost MDT-object for dangling name entry: 'off' (default) or 'on'. Under default mode, when the LFSCK find dangling name entry, it will report the inconsistency but will not repair it. If 'on' is given, then LFSCK will re-create the missed MDT-object.</dd> 
<dt><b>-d</b>, <b>--delay-create-ostobj</b> [<b>on</b>|<b>off</b>]</dt> 
<dd>Delay to create the lost OST-object for dangling LOV EA until orphan OST-objects handled: 'off' (default) or 'on'. If both <b> --create-ostobj </b> and the delay option are 'on', then the LFSCK will NOT create the OST-object to repair dangling LOV EA unless all the OST-objects have been handled. It can avoid reparing dangling LOV EA incorrectly because of LOV EA corruption. The side-effect is that as long as one OST does not join the layout LFSCK or fail to complete the scanning, then reparing dangling LOV EA will be skipped. For a large system with a lot of OSTs, such condition may be a bit strict. The default value is 'off'.</dd> 
<dt><b>-e</b>, <b>--error</b> <i>ERROR_HANDLE</i></dt> 
<dd>With error_handle as 'abort' then if the repair of a file is not possible, then LFSCK will save the current position stop with an error. Otherwise the default behavior is to 'continue' if the repair of a file is not possible.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the usage message.</dd> 
<dt><b>-n</b>, <b>--dryrun</b> [<b>on</b>|<b>off</b>]</dt> 
<dd>Perform a trial run with no changes made, if 'on' or no argument is given. Default is 'off', meaning that any inconsistencies found will be repaired.</dd> 
<dt><b>-o</b>, <b>--orphan</b></dt> 
<dd>Handle orphan objects, such as orphan OST-objects for layout LFSCK by linking them under the .../.lustre/lost+found directory.</dd> 
<dt><b>-r</b>, <b>--reset</b></dt> 
<dd>Set the current position of object iteration to the beginning of the specified device. The non-specified parameters will also be reset to the default. By default the iterator will resume the scanning from the last saved checkpoint position, and other unspecified parameters will be the same as the prior incomplete run.</dd> 
<dt><b>-s</b>, <b>--speed</b> <i>SPEED_LIMIT</i></dt> 
<dd>Set the upper limit of LFSCK processing in objects per second to reduce load on the servers and storage. If no value is specified the saved value is used (if resuming from a checkpoint). Otherwise the default value of 0 is used, which means check the filesystem as quickly as possible.</dd> 
<dt><b>-t</b>, <b>--type</b> <i>LFSCK_TYPE</i>[,<i>LFSCK_TYPE</i>...]</dt> 
<dd>The type of LFSCK checking/repair to execute. If no type is given and the previous run was incomplete or internal consistency checks detected an error, then the same types are used for the next run. Otherwise, the default is to check all types of consistency. Any time LFSCK is triggered on an ldiskfs MDT or OST then OI Scrub is run. Valid types are a comma-separated list of one or more of: <b>scrub</b> to run only the local OI Scrub on ldiskfs targets, <b>namespace</b> for FID-in-dirent and linkEA checking on the MDT(s), <b>layout</b> for MDT-OST cross-reference consistency, and <b>all</b> to run all of the available check types.</dd> 
<dt><b>-w</b>, <b>--window-size</b> <i>SIZE</i></dt> 
<dd>Specifies the maximum number of in-flight request being processed at one time. This controls the load placed on remote OSTs when running <b>layout</b> checks. By default there are at most 1024 outstanding requests.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>lctl-lfsck-start</b> is part of the <b>lustre</b>(7) filesystem package since release 2.3.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-lfsck-query</b>(8), <b>lctl-lfsck-stop</b>(8)</p>
