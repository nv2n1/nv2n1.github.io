---
title: "gflsof(1)"
name: "gflsof"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gflsof/"
description: "gflsof – list currently opened Gfarm files"
---

<p>gflsof – list currently opened Gfarm files</p> <h2>SYNOPSIS</h2>
<p>gflsof [-AW] [-P path] [-D domainname-of-gfsd] [-U domainname-of-user-host] [-u username]</p><p>gflsof [-AW] [-P path] [-D domainname-of-gfsd] [-U domainname-of-user-host] [-u username] -C</p><p>gflsof [-AW] [-P path] [-D domainname-of-gfsd] [-U domainname-of-user-host] [-u username] -G</p><h2>DESCRIPTION</h2>
<p>Displays information about each Gfarm file descriptors, if neither <b>-C</b> nor <b>-G</b> is specified. The USER field shows username, the GPID field shows Gfarm process ID, the FD field shows Gfarm file descriptor number, if the character just after the descriptor number is 'r', it means read-only open, if the character is 'w', it means write-only open, and if the character is 'u', it means read-write open, the TYPE fields shows the type of the inode (REG is a file, DIR is a directory and LNK is a symbolic link), the INODE field shows the inode number, the GEN field shows the generation number of the inode, the SIZE/OFF shows the seek-offset value if the inode is a directory, or the file size if the inode is a file, the CLIENT field shows hostname and port number of the client which is connecting to the gfmd, the GFSD field shows hostname and port number of the gfsd which is connecting to the gfmd.</p>
<p>If <b>-C</b> option is specified, this command shows only hostnames of clients which are opening descriptors.</p>
<p>If <b>-G</b> option is specified, this command shows only hostnames of gfsd which are opening file replicas.</p> <h2>OPTIONS</h2>
<p><b>-A</b></p>
<p>Display information about all users. Only gfarmadm group is allowed to use this option.</p>
<p><b>-W</b></p>
<p>Limit subject descriptors to which are either write-only opened or read-write opened.</p>
<p><b>-P</b> <i>path</i></p>
<p>Specify a pathname or a Gfarm URL to identify metadata server which will be accessed by this command. If not specified, &quot;.&quot; is used as the default value.</p>
<p><b>-D</b> <i>domainname-of-gfsd</i></p>
<p>Limit subject descriptors to which gfsd is currently opening a replica and the gfsd belongs to the specified domain.</p>
<p><b>-U</b> <i>domainname-of-user-host</i></p>
<p>Limit subject descriptors to which client host belongs to the specified domain.</p>
<p><b>-u</b> <i>username</i></p>
<p>Limit subject descriptors to which is opened by the specified user. Only gfarmadm group is allowed to use this option.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. list file descriptors which are opened by myself</b></p>
 <pre>gflsof</pre> 

<p><b>Example 2. list all users' file descriptors</b></p>
 <pre>gflsof -A</pre> 

<p><b>Example 3. list filesystem nodes which are currently opening file replicas in writable mode</b></p>
 <pre>gflsof -AWG</pre> 

<p><b>Example 4. list descriptors that corresponding gfsd processes are opening file replicas in writable mode</b></p>
 <pre>gflsof -AW -D ''</pre> 

<p><b>Example 5. list client hosts which belong to example.org domain and user john is opening descriptors on the hosts</b></p>
 <pre>gflsof -U example.org -u john -C</pre>
