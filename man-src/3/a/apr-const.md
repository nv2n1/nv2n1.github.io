---
title: "APR::Const(3)"
name: "apr-const"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-const/"
description: "APR::Const – Perl Interface for APR Constants"
---

<p>APR::Const – Perl Interface for APR Constants</p> <h2>Synopsis</h2>
<pre><code>  # make the constants available but don't import them
  use APR::Const -compile =&gt; qw(constant names ...);
  
  # w/o the =&gt; syntax sugar
  use APR::Const ("-compile", qw(constant names ...));
  
  # compile and import the constants
  use APR::Const qw(constant names ...);</code></pre><h2>Description</h2>
<p>This package contains constants specific to &quot;APR&quot; features.</p>
<p>Refer to &quot;the Apache2::Const description section&quot; for more information.</p> <h2>Constants</h2> <h3>&quot;:common&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:common);
</pre>
<p>The &quot;:common&quot; group is for XXX constants.</p>
<p><i>&quot;APR::Const::SUCCESS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:error&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:error);
</pre>
<p>The &quot;:error&quot; group is for XXX constants.</p>
<p><i>&quot;APR::Const::EABOVEROOT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EABSOLUTE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EACCES&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Due to possible variants in conditions matching &quot;EACCES&quot;, for checking error codes against this you most likely want to use the &quot;APR::Status::is_EACCES&quot; function instead.</p>
<p><i>&quot;APR::Const::EAGAIN&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>The error <i>Resource temporarily unavailable</i>, may be returned by many different system calls, especially IO calls. Most likely you want to use the &quot;APR::Status::is_EAGAIN&quot; function instead.</p>
<p><i>&quot;APR::Const::EBADDATE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EBADF&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EBADIP&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EBADMASK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EBADPATH&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EBUSY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ECONNABORTED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Due to possible variants in conditions matching &quot;ECONNABORTED&quot;, for checking error codes against this you most likely want to use the &quot;APR::Status::is_ECONNABORTED&quot; function instead.</p>
<p><i>&quot;APR::Const::ECONNREFUSED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ECONNRESET&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Due to possible variants in conditions matching &quot;ECONNRESET&quot;, for checking error codes against this you most likely want to use the &quot;APR::Status::is_ECONNRESET&quot; function instead.</p>
<p><i>&quot;APR::Const::EDSOOPEN&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EEXIST&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EFTYPE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EGENERAL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EHOSTUNREACH&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EINCOMPLETE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EINIT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EINPROGRESS&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EINTR&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EINVAL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EINVALSOCK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EMFILE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EMISMATCH&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENAMETOOLONG&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::END&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENETUNREACH&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENFILE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENODIR&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOENT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Due to possible variants in conditions matching &quot;ENOENT&quot;, for checking error codes against this you most likely want to use the &quot;APR::Status::is_ENOENT&quot; function instead.</p>
<p><i>&quot;APR::Const::ENOLOCK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOMEM&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOPOLL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOPOOL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOPROC&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOSHMAVAIL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOSOCKET&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOSPC&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOSTAT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOTDIR&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOTEMPTY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOTHDKEY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOTHREAD&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOTIME&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOTIMPL&quot;</i><i></i></p>
<p>Something is not implemented</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ENOTSOCK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EOF&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Due to possible variants in conditions matching &quot;EOF&quot;, for checking error codes against this you most likely want to use the &quot;APR::Status::is_EOF&quot; function instead.</p>
<p><i>&quot;APR::Const::EPATHWILD&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EPIPE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EPROC_UNKNOWN&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ERELATIVE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ESPIPE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ESYMNOTFOUND&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::ETIMEDOUT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::EXDEV&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:fopen&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:fopen);
</pre>
<p>The &quot;:fopen&quot; group is for XXX constants.</p>
<p><i>&quot;APR::Const::FOPEN_BINARY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FOPEN_BUFFERED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FOPEN_CREATE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FOPEN_DELONCLOSE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FOPEN_EXCL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FOPEN_PEND&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FOPEN_READ&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FOPEN_TRUNCATE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FOPEN_WRITE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:filepath&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:filepath);
</pre>
<p>The &quot;:filepath&quot; group is for XXX constants.</p>
<p><i>&quot;APR::Const::FILEPATH_ENCODING_LOCALE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILEPATH_ENCODING_UNKNOWN&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILEPATH_ENCODING_UTF8&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILEPATH_NATIVE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILEPATH_NOTABOVEROOT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILEPATH_NOTABSOLUTE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILEPATH_NOTRELATIVE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILEPATH_SECUREROOT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILEPATH_SECUREROOTTEST&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILEPATH_TRUENAME&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:fprot&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:fprot);
</pre>
<p>The &quot;:fprot&quot; group is used by &quot;$finfo-&gt;protection&quot;.</p>
<p><i>&quot;APR::Const::FPROT_GEXECUTE&quot;</i><i></i></p>
<p>Execute by group</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FPROT_GREAD&quot;</i><i></i></p>
<p>Read by group</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FPROT_GSETID&quot;</i><i></i></p>
<p>Set group id</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FPROT_GWRITE&quot;</i><i></i></p>
<p>Write by group</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FPROT_OS_DEFAULT&quot;</i><i></i></p>
<p>use OS's default permissions</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FPROT_UEXECUTE&quot;</i><i></i></p>
<p>Execute by user</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FPROT_UREAD&quot;</i><i></i></p>
<p>Read by user</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FPROT_USETID&quot;</i><i></i></p>
<p>Set user id</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FPROT_UWRITE&quot;</i><i></i></p>
<p>Write by user</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FPROT_WEXECUTE&quot;</i><i></i></p>
<p>Execute by others</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FPROT_WREAD&quot;</i><i></i></p>
<p>Read by others</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FPROT_WSTICKY&quot;</i><i></i></p>
<p>Sticky bit</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FPROT_WWRITE&quot;</i><i></i></p>
<p>Write by others</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:filetype&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:filetype);
</pre>
<p>The &quot;:filetype&quot; group is used by &quot;$finfo-&gt;filetype&quot;.</p>
<p><i>&quot;APR::Const::FILETYPE_BLK&quot;</i><i></i></p>
<p>a file is a block device</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILETYPE_CHR&quot;</i><i></i></p>
<p>a file is a character device</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILETYPE_DIR&quot;</i><i></i></p>
<p>a file is a directory</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILETYPE_LNK&quot;</i><i></i></p>
<p>a file is a symbolic link</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILETYPE_NOFILE&quot;</i><i></i></p>
<p>the file type is undedetermined.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILETYPE_PIPE&quot;</i><i></i></p>
<p>a file is a FIFO or a pipe.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILETYPE_REG&quot;</i><i></i></p>
<p>a file is a regular file.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILETYPE_SOCK&quot;</i><i></i></p>
<p>a file is a [unix domain] socket.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FILETYPE_UNKFILE&quot;</i><i></i></p>
<p>a file is of some other unknown type or the type cannot be determined.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:finfo&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:finfo);
</pre>
<p>The &quot;:finfo&quot; group is used by stat() and &quot;$finfo-&gt;valid&quot;.</p>
<p><i>&quot;APR::Const::FINFO_ATIME&quot;</i><i></i></p>
<p>Access Time</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_CSIZE&quot;</i><i></i></p>
<p>Storage size consumed by the file</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_CTIME&quot;</i><i></i></p>
<p>Creation Time</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_DEV&quot;</i><i></i></p>
<p>Device</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_DIRENT&quot;</i><i></i></p>
<p>an atomic unix <b>apr_dir_read()</b></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_GPROT&quot;</i><i></i></p>
<p>Group protection bits</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_GROUP&quot;</i><i></i></p>
<p>Group id</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_ICASE&quot;</i><i></i></p>
<p>whether device is case insensitive</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_IDENT&quot;</i><i></i></p>
<p>device and inode</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_INODE&quot;</i><i></i></p>
<p>Inode</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_LINK&quot;</i><i></i></p>
<p>Stat the link not the file itself if it is a link</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_MIN&quot;</i><i></i></p>
<p>type, mtime, ctime, atime, size</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_MTIME&quot;</i><i></i></p>
<p>Modification Time</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_NAME&quot;</i><i></i></p>
<p>name in proper case</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_NLINK&quot;</i><i></i></p>
<p>Number of links</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_NORM&quot;</i><i></i></p>
<p>All fields provided by an atomic unix <b>apr_stat()</b></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_OWNER&quot;</i><i></i></p>
<p>user and group</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_PROT&quot;</i><i></i></p>
<p>all protections</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_SIZE&quot;</i><i></i></p>
<p>Size of the file</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_TYPE&quot;</i><i></i></p>
<p>Type</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_UPROT&quot;</i><i></i></p>
<p>User protection bits</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_USER&quot;</i><i></i></p>
<p>User id</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FINFO_WPROT&quot;</i><i></i></p>
<p>World protection bits</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:flock&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:flock);
</pre>
<p>The &quot;:flock&quot; group is for XXX constants.</p>
<p><i>&quot;APR::Const::FLOCK_EXCLUSIVE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FLOCK_NONBLOCK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FLOCK_SHARED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::FLOCK_TYPEMASK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:hook&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:hook);
</pre>
<p>The &quot;:hook&quot; group is for XXX constants.</p>
<p><i>&quot;APR::Const::HOOK_FIRST&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::HOOK_LAST&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::HOOK_MIDDLE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::HOOK_REALLY_FIRST&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::HOOK_REALLY_LAST&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:limit&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:limit);
</pre>
<p>The &quot;:limit&quot; group is for XXX constants.</p>
<p><i>&quot;APR::Const::LIMIT_CPU&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::LIMIT_MEM&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::LIMIT_NOFILE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::LIMIT_NPROC&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:lockmech&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:lockmech);
</pre>
<p>The &quot;:lockmech&quot; group is for XXX constants.</p>
<p><i>&quot;APR::Const::LOCK_DEFAULT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::LOCK_FCNTL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::LOCK_FLOCK&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::LOCK_POSIXSEM&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::LOCK_PROC_PTHREAD&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::LOCK_SYSVSEM&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:poll&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:poll);
</pre>
<p>The &quot;:poll&quot; group is used by &quot;poll&quot;.</p>
<p><i>&quot;APR::Const::POLLERR&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Pending error</p>
<p><i>&quot;APR::Const::POLLHUP&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Hangup occurred</p>
<p><i>&quot;APR::Const::POLLIN&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Can read without blocking</p>
<p><i>&quot;APR::Const::POLLNVAL&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Descriptor invalid</p>
<p><i>&quot;APR::Const::POLLOUT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Can write without blocking</p>
<p><i>&quot;APR::Const::POLLPRI&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Priority data available</p> <h3>&quot;:read_type&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:read_type);
</pre>
<p>The &quot;:read_type&quot; group is for IO constants.</p>
<p><i>&quot;APR::Const::BLOCK_READ&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>the read function blocks</p>
<p><i>&quot;APR::Const::NONBLOCK_READ&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>the read function does not block</p> <h3>&quot;:shutdown_how&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:shutdown_how);
</pre>
<p>The &quot;:shutdown_how&quot; group is for XXX constants.</p>
<p><i>&quot;APR::Const::SHUTDOWN_READ&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::SHUTDOWN_READWRITE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::SHUTDOWN_WRITE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:socket&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:socket);
</pre>
<p>The &quot;:socket&quot; group is for the &quot;APR::Socket&quot; object constants, in methods &quot;opt_get&quot; and &quot;opt_set&quot;.</p>
<p>The following section discusses in detail each of the &quot;:socket&quot; constants.</p>
<p><i>&quot;APR::Const::SO_DEBUG&quot;</i><i></i></p>
<p>Possible values:</p>
<p>XXX</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Turns on debugging information</p>
<p><i>&quot;APR::Const::SO_DISCONNECTED&quot;</i><i></i></p>
<p>Queries the disconnected state of the socket. (Currently only used on Windows)</p>
<p>Possible values:</p>
<p>XXX</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::SO_KEEPALIVE&quot;</i><i></i></p>
<p>Keeps connections active</p>
<p>Possible values:</p>
<p>XXX</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::SO_LINGER&quot;</i><i></i></p>
<p>Lingers on close if data is present</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::SO_NONBLOCK&quot;</i><i></i></p>
<p>Turns blocking IO mode on/off for socket.</p>
<p>Possible values:</p>

<pre>  1 nonblocking
  0 blocking
</pre>
<p>For example, to set a socket to a blocking IO mode:</p>

<pre>  use APR::Socket ();
  use APR::Const    -compile =&gt; qw(SO_NONBLOCK);
  ...
  if ($socket-&gt;opt_get(APR::Const::SO_NONBLOCK)) {
      $socket-&gt;opt_set(APR::Const::SO_NONBLOCK =&gt; 0);
  }
</pre>
<p>You don't have to query for this option, before setting it. It was done for the demonstration purpose.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::SO_RCVBUF&quot;</i><i></i></p>
<p>Controls the &quot;ReceiveBufferSize&quot; setting</p>
<p>Possible values:</p>
<p>XXX</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::SO_REUSEADDR&quot;</i><i></i></p>
<p>The rules used in validating addresses supplied to bind should allow reuse of local addresses.</p>
<p>Possible values:</p>
<p>XXX</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::SO_SNDBUF&quot;</i><i></i></p>
<p>Controls the &quot;SendBufferSize&quot; setting</p>
<p>Possible values:</p>
<p>XXX</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;:status&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:status);
</pre>
<p>The &quot;:status&quot; group is for the API that return status code, or set the error variable XXXXXX.</p>
<p>The following section discusses in detail each of the available &quot;:status&quot; constants.</p>
<p><i>&quot;APR::Const::TIMEUP&quot;</i><i></i></p>
<p>The operation did not finish before the timeout.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Due to possible variants in conditions matching &quot;TIMEUP&quot;, for checking error codes against this you most likely want to use the &quot;APR::Status::is_TIMEUP&quot; function instead.</p> <h3>&quot;:table&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:table);
</pre>
<p>The &quot;:table&quot; group is for overlap() and compress() constants. See &quot;APR::Table&quot; for details.</p>
<p><i>&quot;APR::Const::OVERLAP_TABLES_MERGE&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;APR::Table::compress&quot; and &quot;APR::Table::overlap&quot;.</p>
<p><i>&quot;APR::Const::OVERLAP_TABLES_SET&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;APR::Table::compress&quot; and &quot;APR::Table::overlap&quot;.</p> <h3>&quot;:uri&quot;</h3>
<pre>  use APR::Const -compile =&gt; qw(:uri);
</pre>
<p>The &quot;:uri&quot; group of constants is for manipulating URIs.</p>
<p><i>&quot;APR::Const::URI_ACAP_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_FTP_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_GOPHER_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_HTTPS_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_HTTP_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_IMAP_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_LDAP_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_NFS_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_NNTP_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_POP_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_PROSPERO_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_RTSP_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_SIP_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_SNEWS_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_SSH_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_TELNET_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_TIP_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_UNP_OMITPASSWORD&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;APR::URI::unparse&quot;.</p>
<p><i>&quot;APR::Const::URI_UNP_OMITPATHINFO&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;APR::URI::unparse&quot;.</p>
<p><i>&quot;APR::Const::URI_UNP_OMITQUERY&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;APR::URI::unparse&quot;.</p>
<p><i>&quot;APR::Const::URI_UNP_OMITSITEPART&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;APR::URI::unparse&quot;.</p>
<p><i>&quot;APR::Const::URI_UNP_OMITUSER&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;APR::URI::unparse&quot;.</p>
<p><i>&quot;APR::Const::URI_UNP_OMITUSERINFO&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>&quot;APR::Const::URI_UNP_REVEALPASSWORD&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;APR::URI::unparse&quot;.</p>
<p><i>&quot;APR::Const::URI_WAIS_DEFAULT_PORT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>Other Constants</h3>
<p><i>&quot;APR::PerlIO::PERLIO_LAYERS_ARE_ENABLED&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;APR::PerlIO::Constants&quot;)</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
