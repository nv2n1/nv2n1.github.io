---
title: "ausyscall(8)"
name: "ausyscall"
section: "8"
letter: "a"
url: "/docs/linux/man/8-ausyscall/"
description: "ausyscall – a program that allows mapping syscall names and numbers"
---

<p>ausyscall – a program that allows mapping syscall names and numbers</p> <h2>SYNOPSIS</h2>
<pre><code>ausyscall [arch] name | number | --dump | --exact</code></pre><h2>DESCRIPTION</h2>
<p><b>ausyscall</b> is a program that prints out the mapping from syscall name to number and reverse for the given arch. The arch can be anything returned by `uname -m`. If arch is not given, the program will take a guess based on the running image. Or for convenience, you can pass <b>b32</b> or <b>b64</b> to use the current arch but a specific ABI. You may give the syscall name or number and it will find the opposite. You can also dump the whole table with the --dump option. By default a syscall name lookup will be a substring match meaning that it will try to match all occurrences of the given name with syscalls. So giving a name of chown will match both fchown and chown as any other syscall with chown in its name. If this behavior is not desired, pass the --exact flag and it will do an exact string match.</p>
<p>The program takes the special arch, <b>uring,</b> to denote that you want to specify io_uring operations. In this case, the arch must be given because it will otherwise detect the underlying hardware.</p>
<p>This program can be used to verify syscall numbers on a biarch platform for rule optimization. For example, suppose you had an auditctl rule:</p>
<p><b>-a always, exit -S open -F exit=-EPERM -k fail-open</b></p>
<p>If you wanted to verify that both 32 and 64 bit programs would be audited, run &quot;ausyscall i386 open&quot; and then &quot;ausyscall x86_64 open&quot;. (Or use the b32 and b64 option.) Look at the returned numbers. If they are different, you will have to write two auditctl rules to get complete coverage.</p>

<pre><b>-a always,exit -F arch=b32 -S open -F exit=-EPERM -k fail-open</b>
<b>-a always,exit -F arch=b64 -S open -F exit=-EPERM -k fail-open</b></pre>
<p>For more information about a specific syscall, use the man program and pass the number 2 as an argument to make sure that you get the syscall information rather than a shell script program or glibc function call of the same name. For example, if you wanted to learn about the open syscall, type: man 2 open.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dump</b></dt> 
<dd>Print all syscalls for the given arch</dd> 
<dt><b>--exact</b></dt> 
<dd>Instead of doing a partial word match, match the given syscall name exactly.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ausearch/">ausearch</a></b>(8), <b><a href="/docs/linux/man/8-auditctl/">auditctl</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
