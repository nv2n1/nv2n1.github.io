---
title: "CPAN::SQLite::Util(3)"
name: "cpan-sqlite-util"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-sqlite-util/"
description: "CPAN::SQLite::Util – export some common data structures used by CPAN::SQLite::*"
---

<p>CPAN::SQLite::Util – export some common data structures used by CPAN::SQLite::*</p> <h2>VERSION</h2>
<p>version 0.220</p> <h2>DESCRIPTION</h2>
<p>This module exports some common data structures used by other <i>CPAN::Search::Lite::*</i> modules. At present these are</p>
<ul> <li>$table_id <p>This is a hash reference whose keys are the tables used and whose values are the associated primary keys.</p> </li> <li>$full_id <p>This is a hash reference whose keys are the primary keys of the tables and whose values are the associated fully qualified primary keys (ie, with the table name prepended).</p> </li> <li>$mode_info <p>This is a hash reference whose keys are the allowed modes of <i>CPAN::Search::Lite::Query</i> and whose associated values are hash references with keys &quot;id&quot;, &quot;name&quot;, and &quot;text&quot; describing what columns to use for that key.</p> </li> <li>$query_info <p>This is a hash reference whose purpose is to provide shortcuts to making queries using <i>CPAN::Search::Lite::Query</i>. The keys of this reference is the shortcut name, and the associated value is a hash reference specifying the required <i>mode</i> and <i>type</i> keys.</p> </li> <li>&quot;vcmp&quot; <p>This routine, used as</p>  <pre>  if (vcmp($v1, $v2) &gt; 0) {
    print &quot;$v1 is higher than $v2\n&quot;;
  }
    </pre> <p>is used to compare two versions, and returns 1/0/-1 if the first argument is considered higher/equal/lower than the second. It uses &quot;Sort::Versions&quot;.</p> </li>
</ul>
