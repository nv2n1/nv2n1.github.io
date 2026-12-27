---
title: "AnyDBM_File(3)"
name: "anydbm_file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anydbm_file/"
description: "AnyDBM_File – provide framework for multiple DBMs"
---

<p>AnyDBM_File – provide framework for multiple DBMs</p>
<p>NDBM_File, DB_File, GDBM_File, SDBM_File, ODBM_File - various DBM implementations</p> <h2>SYNOPSIS</h2>
<pre><code>    use AnyDBM_File;</code></pre><h2>DESCRIPTION</h2>
<p>This module is a &quot;pure virtual base class&quot;--it has nothing of its own. It's just there to inherit from one of the various DBM packages. It prefers ndbm for compatibility reasons with Perl 4, then Berkeley DB (See DB_File), GDBM, SDBM (which is always there--it comes with Perl), and finally ODBM. This way old programs that used to use NDBM via <b>dbmopen()</b> can still do so, but new ones can reorder @ISA:</p>

<pre>    BEGIN { @AnyDBM_File::ISA = qw(DB_File GDBM_File NDBM_File) }
    use AnyDBM_File;
</pre>
<p>Having multiple DBM implementations makes it trivial to copy database formats:</p>

<pre>    use Fcntl; use NDBM_File; use DB_File;
    tie %newhash,  'DB_File', $new_filename, O_CREAT|O_RDWR;
    tie %oldhash,  'NDBM_File', $old_filename, 1, 0;
    %newhash = %oldhash;
</pre> <h3>DBM Comparisons</h3>
<p>Here's a partial table of features the different packages offer:</p>

<pre>                         odbm    ndbm    sdbm    gdbm    bsd-db
                         ----    ----    ----    ----    ------
 Linkage comes w/ perl   yes     yes     yes     yes     yes
 Src comes w/ perl       no      no      yes     no      no
 Comes w/ many unix os   yes     yes[0]  no      no      no
 Builds ok on !unix      ?       ?       yes     yes     ?
 Code Size               ?       ?       small   big     big
 Database Size           ?       ?       small   big?    ok[1]
 Speed                   ?       ?       slow    ok      fast
 FTPable                 no      no      yes     yes     yes
 Easy to build          N/A     N/A      yes     yes     ok[2]
 Size limits             1k      4k      1k[3]   none    none
 Byte-order independent  no      no      no      no      yes
 Licensing restrictions  ?       ?       no      yes     no
</pre>
<dl> 
<dt>[0]</dt> 
<dd>on mixed universe machines, may be in the bsd compat library, which is often shunned.</dd> 
<dt>[1]</dt> 
<dd>Can be trimmed if you compile for one access method.</dd> 
<dt>[2]</dt> 
<dd>See DB_File. Requires symbolic links.</dd> 
<dt>[3]</dt> 
<dd>By default, but can be redefined.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dbm</b>(3), <b>ndbm</b>(3), <b>DB_File</b>(3), perldbmfilter</p>
