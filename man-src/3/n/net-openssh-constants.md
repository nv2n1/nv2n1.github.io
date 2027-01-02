---
title: "Net::OpenSSH::Constants(3)"
name: "net-openssh-constants"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openssh-constants/"
description: "Net::OpenSSH::Constants – Constant definitions for Net::OpenSSH"
---

<p>Net::OpenSSH::Constants – Constant definitions for Net::OpenSSH</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenSSH::Constants qw(:error);</code></pre><h2>DESCRIPTION</h2>
<p>This module exports the following constants:</p>
<dl> 
<dt>:error</dt> 
<dd> <pre>  OSSH_MASTER_FAILED - some error related to the master SSH connection happened
  OSSH_SLAVE_FAILED - some error related to a slave SSH connection happened
  OSSH_SLAVE_PIPE_FAILED - unable to create pipe to communicate with slave process
  OSSH_SLAVE_TIMEOUT - slave process timeout
  OSSH_SLAVE_CMD_FAILED - child process exited with a non zero status
  OSSH_SLAVE_SFTP_FAILED - creation of SFTP client failed
  OSSH_ENCODING_ERROR - some error related to the encoding/decoding of strings happened
    </pre> </dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008, 2009 by Salvador Fandiño (sfandino@yahoo.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
