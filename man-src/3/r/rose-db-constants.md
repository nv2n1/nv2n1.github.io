---
title: "Rose::DB::Constants(3)"
name: "rose-db-constants"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-constants/"
description: "Rose::DB::Constants – Symbolic names for important Rose::DB constants."
---

<p>Rose::DB::Constants – Symbolic names for important Rose::DB constants.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Constants qw(IN_TRANSACTION);
  ...
  $ret = $db-&gt;begin_work or die $db-&gt;error;
  ...
  unless($ret == IN_TRANSACTION)
  {
    $db-&gt;commit or die $db-&gt;error;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module contains and optionally exports symbolic names for important Rose::DB constants. The only constant defined so far is &quot;IN_TRANSACTION&quot;. See the documentation for Rose::DB's begin_work() object method for more information on this constant.</p>
<p>This module inherits from &quot;Exporter&quot;. No symbols are exported by default.</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
