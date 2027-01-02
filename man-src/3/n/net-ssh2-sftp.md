---
title: "Net::SSH2::SFTP(3)"
name: "net-ssh2-sftp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ssh2-sftp/"
description: "Net::SSH2::SFTP – SSH 2 Secure FTP object"
---

<p>Net::SSH2::SFTP – SSH 2 Secure FTP object</p> <h2>DESCRIPTION</h2>
<p>An SFTP object is created by the Net::SSH2 &quot;sftp&quot; method.</p> <h3>error</h3>
<p>Returns the last SFTP error (one of the LIBSSH2_FX_* constants). Use this when Net::SSH2::error returns LIBSSH2_ERROR_SFTP_PROTOCOL. In list context, returns (code, error name).</p> <h3>die_with_error( [message] )</h3>
<p>Calls &quot;die&quot; with the given message and the error information from the object appended.</p> <h3>open ( file [, flags [, mode ]]] )</h3>
<p>Open or create a file on the remote host. The flags are the standard O_RDONLY, O_WRONLY, O_RDWR, O_APPEND, O_CREAT, O_TRUNC, and O_EXCL, which may be combined as usual. Flags default to O_RDONLY and mode to 0666 (create only). Returns a Net::SSH2::File object on success.</p> <h3>opendir ( dir )</h3>
<p>Open a directory on the remote host; returns a Net::SSH2::Dir object on success.</p> <h3>unlink ( file )</h3>
<p>Delete the remote file.</p> <h3>rename ( old, new [, flags ] )</h3>
<p>Rename old to new. Flags are taken from LIBSSH2_SFTP_RENAME_*, and may be combined; the default is to use all (overwrite, atomic, native).</p> <h3>mkdir ( path [, mode ] )</h3>
<p>Create directory; mode defaults to 0777.</p> <h3>rmdir ( path )</h3>
<p>Remove directory.</p> <h3>stat ( path [, follow ] )</h3>
<p>Get file attributes for the given path. If follow is set (default), will follow symbolic links. On success, returns a hash containing the following:</p>
<dl> 
<dt>mode</dt> 
 
<dt>size</dt> 
 
<dt>uid</dt> 
 
<dt>gid</dt> 
 
<dt>atime</dt> 
 
<dt>mtime</dt> 

</dl> <h3>setstat ( path, key, value... )</h3>
<p>Set file attributes for given path; keys are the same as those returned by stat; note that it's not necessary to pass them all.</p> <h3>symlink ( path, target [, type ] )</h3>
<p>Create a symbolic link to a given target.</p> <h3>readlink ( path )</h3>
<p>Return the target of the given link, undef on failure.</p> <h3>realpath ( path )</h3>
<p>Resolve a filename's path; returns the resolved path, or undef on error.</p> <h2>SEE ALSO</h2>
<p>Net::SSH2.</p>
<p>Check Net::SFTP::Foreign for a high level, perlish and easy to use SFTP client module. It can work on top of Net::SSH2 via the Net::SFTP::Foreign::Backend::Net_SSH2 backend module.</p> <h2>AUTHOR</h2>
<p>David B. Robins, &lt;dbrobins@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005, 2006 by David B. Robins; all rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.0 or, at your option, any later version of Perl 5 you may have available.</p>
