---

title: "audit2allow(1)"
name: "audit2allow"
section: "1"
letter: "a"
url: "/docs/linux/man/1-audit2allow/"
description: "audit2allow – generate SELinux policy allow/dontaudit rules from logs of denied operations"
---

<p><b>audit2allow</b> - generate SELinux policy allow/dontaudit rules from logs of denied operations</p>
<p><b>audit2why</b> - translates SELinux audit messages into a description of why the access was denied (audit2allow -w)</p>
 <h2>SYNOPSIS</h2>
<pre><code>audit2allow [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-a | --all</b></dt> 
<dd>Read input from audit and message log, conflicts with -i</dd> 
<dt><b>-b | --boot</b></dt> 
<dd>Read input from audit messages since last boot, conflicts with -i</dd> 
<dt><b>-d | --dmesg</b></dt> 
<dd>Read input from output of <i>/bin/dmesg.</i> Note that all audit messages are not available via dmesg when auditd is running; use &quot;ausearch -m avc | audit2allow&quot; or &quot;-a&quot; instead.</dd> 
<dt><b>-D | --dontaudit</b></dt> 
<dd>Generate dontaudit rules (Default: allow)</dd> 
<dt><b>-e | --explain</b></dt> 
<dd>Fully explain generated output</dd> 
<dt><b>-h | --help</b></dt> 
<dd>Print a short usage message</dd> 
<dt><b>-i &lt;inputfile&gt; | --input &lt;inputfile&gt;</b></dt> 
<dd>Read input from <i>&lt;inputfile&gt;</i></dd> 
<dt><b>--interface-info=&lt;interface_info_file&gt;</b></dt> 
<dd>Read interface information from <i>&lt;interface_info_file&gt;</i></dd> 
<dt><b>-l | --lastreload</b></dt> 
<dd>Read input only after last policy reload</dd> 
<dt><b>-m &lt;modulename&gt; | --module &lt;modulename&gt;</b></dt> 
<dd>Generate module/require output &lt;modulename&gt;</dd> 
<dt><b>-M &lt;modulename&gt;</b></dt> 
<dd>Generate loadable module package, conflicts with -o</dd> 
<dt><b>-C</b></dt> 
<dd>Generate CIL output, conflicts with -M</dd> 
<dt><b>-p &lt;policyfile&gt; | --policy &lt;policyfile&gt;</b></dt> 
<dd>Policy file to use for analysis</dd> 
<dt><b>--perm-map &lt;perm_map_file&gt;</b></dt> 
<dd>Read permission map from <i>&lt;perm_map_file&gt;</i></dd> 
<dt><b>-o &lt;outputfile&gt; | --output &lt;outputfile&gt;</b></dt> 
<dd>Append output to <i>&lt;outputfile&gt;</i></dd> 
<dt><b>-r | --requires</b></dt> 
<dd>Generate require output syntax for loadable modules.</dd> 
<dt><b>-N | --noreference</b></dt> 
<dd>Do not generate reference policy, traditional style allow rules. This is the default behavior.</dd> 
<dt><b>-R | --reference</b></dt> 
<dd>Generate reference policy using installed macros. This attempts to match denials against interfaces and may be inaccurate.</dd> 
<dt><b>-t &lt;type_regex&gt; | --type=&lt;type_regex&gt;</b></dt> 
<dd>Only process messages with a type that matches this regex</dd> 
<dt><b>-x | --xperms</b></dt> 
<dd>Generate extended permission access vector rules</dd> 
<dt><b>-w | --why</b></dt> 
<dd>Translates SELinux audit messages into a description of why the access was denied  </dd> 
<dt><b>-v | --verbose</b></dt> 
<dd>Turn on verbose output  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>This utility scans the logs for messages logged when the system denied permission for operations, and generates a snippet of policy rules which, if loaded into policy, might have allowed those operations to succeed. However, this utility only generates Type Enforcement (TE) allow rules. Certain permission denials may require other kinds of policy changes, e.g. adding an attribute to a type declaration to satisfy an existing constraint, adding a role allow rule, or modifying a constraint. The <b>audit2why</b>(8) utility may be used to diagnose the reason when it is unclear.</p>
<p>Care must be exercised while acting on the output of this utility to ensure that the operations being permitted do not pose a security threat. Often it is better to define new domains and/or types, or make other structural changes to narrowly allow an optimal set of operations to succeed, as opposed to blindly implementing the sometimes broad changes recommended by this utility. Certain permission denials are not fatal to the application, in which case it may be preferable to simply suppress logging of the denial via a 'dontaudit' rule rather than an 'allow' rule.</p> <h2>EXAMPLE</h2>
<pre><b>NOTE: These examples are for systems using the audit package. If you do</b>
<b>not use the audit package, the AVC messages will be in /var/log/messages.</b>
<b>Please substitute /var/log/messages for /var/log/audit/audit.log in the</b>
<b>examples.</b></pre>
<pre><b>Using audit2allow to generate module policy</b>
$ cat /var/log/audit/audit.log | audit2allow -m local &gt; local.te
$ cat local.te
module local 1.0;
require {
        class file {  getattr open read };
        type myapp_t;
        type etc_t;
 };
allow myapp_t etc_t:file { getattr open read };
&lt;review local.te and customize as desired&gt;
<b>Using audit2allow to generate module policy using reference policy</b>
$ cat /var/log/audit/audit.log | audit2allow -R -m local &gt; local.te
$ cat local.te
policy_module(local, 1.0)
gen_require(`
        type myapp_t;
        type etc_t;
')
files_read_etc_files(myapp_t)
&lt;review local.te and customize as desired&gt;
<b>Building module policy using Makefile</b>
# SELinux provides a policy devel environment under
# /usr/share/selinux/devel including all of the shipped
# interface files.
# You can create a te file and compile it by executing
$ make -f /usr/share/selinux/devel/Makefile local.pp
# This make command will compile a local.te file in the current
# directory. If you did not specify a &quot;pp&quot; file, the make file
# will compile all &quot;te&quot; files in the current directory.  After
# you compile your te file into a &quot;pp&quot; file, you need to install
# it using the semodule command.
$ semodule -i local.pp
<b>Building module policy manually</b>
# Compile the module
$ checkmodule -M -m -o local.mod local.te
# Create the package 
$ semodule_package -o local.pp -m local.mod
# Load the module into the kernel
$ semodule -i local.pp
<b>Using audit2allow to generate and build module policy</b>
$ cat /var/log/audit/audit.log | audit2allow -M local
Generating type enforcement file: local.te
Compiling policy: checkmodule -M -m -o local.mod local.te
Building package: semodule_package -o local.pp -m local.mod
******************** IMPORTANT ***********************
In order to load this newly created policy package into the kernel,
you are required to execute
semodule -i local.pp
<b>Using audit2allow to generate monolithic (non-module) policy</b>
$ cd /etc/selinux/$SELINUXTYPE/src/policy
$ cat /var/log/audit/audit.log | audit2allow &gt;&gt; domains/misc/local.te
$ cat domains/misc/local.te
allow cupsd_config_t unconfined_t:fifo_file { getattr ioctl };
&lt;review domains/misc/local.te and customize as desired&gt;
$ make load
</pre> <h2>AUTHOR</h2>
<p>This manual page was written by <i>Manoj Srivastava &lt;srivasta@debian.org&gt;,</i> for the Debian GNU/Linux system. It was updated by Dan Walsh &lt;dwalsh@redhat.com&gt;</p>
<p>The <b>audit2allow</b> utility has contributions from several people, including <i>Justin R. Smith</i> and <i>Yuichi Nakamura.</i> and <i>Dan Walsh</i></p>
