---
title: "Net::OpenSSH::Parallel::Constants(3)"
name: "net-openssh-parallel-constants"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openssh-parallel-constants/"
description: "Net::OpenSSH::Parallel::Constants – Constant definitions for Net::OpenSSH::Parallel"
---

<p>Net::OpenSSH::Parallel::Constants – Constant definitions for Net::OpenSSH::Parallel</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenSSH::Parallel::Constants qw(:error :on_error);</code></pre><h2>DESCRIPTION</h2>
<p>This module exports all the constants available from Net::OpenSSH plus the following ones:</p>
<dl> 
<dt>:error</dt> 
<dd>Besides the error codes defined in Net::OpenSSH this module also defines:  <pre>  OSSH_JOIN_FAILED
  OSSH_ABORTED
  OSSH_GOTO_FAILED
    </pre> </dd> 
<dt>:on_error</dt> 
<dd> <pre>  OSSH_ON_ERROR_IGNORE
  OSSH_ON_ERROR_RETRY
  OSSH_ON_ERROR_DONE
  OSSH_ON_ERROR_ABORT
  OSSH_ON_ERROR_ABORT_ALL
    </pre> </dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009, 2011, 2012 by Salvador Fandiño (sfandino@yahoo.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
