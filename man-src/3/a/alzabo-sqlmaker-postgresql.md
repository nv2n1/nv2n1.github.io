---
title: "Alzabo::SQLMaker::PostgreSQL(3)"
name: "alzabo-sqlmaker-postgresql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-sqlmaker-postgresql/"
description: "Alzabo::SQLMaker::PostgreSQL – Alzabo SQL making class for PostgreSQL"
---

<p>Alzabo::SQLMaker::PostgreSQL – Alzabo SQL making class for PostgreSQL</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::SQLMaker;
  my $sql = Alzabo::SQLMaker-&gt;new( sql =&gt; 'PostgreSQL' );</code></pre><h2>DESCRIPTION</h2>
<p>PostgreSQL-specific SQL creation.</p> <h2>METHODS</h2>
<p>Almost all of the functionality inherited from &quot;Alzabo::SQLMaker&quot; as is. The only overridden methods are &quot;limit()&quot; and &quot;get_limit()&quot;, as PostgreSQL does allow for a &quot;LIMIT&quot; clause in its SQL.</p> <h2>EXPORTED SQL FUNCTIONS</h2>
<p>SQL may be imported by name or by tags. They take arguments as documented in the PostgreSQL documentation (version 3.23.39). The functions (organized by tag) are:</p> <h3>:math</h3>
<pre> PI
 RANDOM
 ABD
 CEIL
 DEGREES
 FLOOR
 FACTORIAL
 SQRT
 CBRT
 EXP
 LN
 RADIANS
 ACOS
 ASIN
 ATAN
 ATAN2
 COS
 COT
 SIN
 TAN
 ROUND
 TRUNC
 LOG
 POW
 MOD
 TO_CHAR
</pre> <h3>:string</h3>
<pre> LENGTH
 CHAR_LENGTH
 CHARACTER_LENGTh
 OCTET_LENGTH
 TIRM
 UPPER
 LOWER
 INITCAP
 ASCII
 TO_ASCII
 STRPOS
 POSITION
 TO_NUMBER
 TO_DATE
 TO_TIMESTAMP
 REPEAT
 RPAD
 LPAD
 SUBSTR
</pre> <h3>:datetime</h3>
<pre> NOW
 CURRENT_DATE
 CURRENT_TIME
 CURRENT_TIMESTAMP
 TIMEOFDAY
 ISFINIT
 TIMESTAMP
 TO_CHAR
 DATE_PART
 DATE_TRUNC
 EXTRACT
 OVERLAPS
</pre> <h3>:network</h3>
<pre> BROADCAST
 HOST
 NETMASK
 MASKLEN
 NETWORK
 TEXT
 ABBREV
</pre> <h3>:aggregate</h3>
<p>These are functions which operate on an aggregate set of values all at once.</p>

<pre> COUNT
 AVG
 MIN
 MAX
 SUM
 STDDEV
 VARIANCE
</pre> <h3>:system</h3>
<p>These are functions which return information about the Postgres server.</p>

<pre> CURRENT_USER
 SYSTEM_USER
 USER
</pre> <h3>:control</h3>
<p>These are flow control functions:</p>

<pre> NULLIF
 COALESCE
</pre> <h3>:misc</h3>
<p>These are functions which don't fit into any other categories.</p>

<pre> ENCRYPT
 ENCODE
 DECODE
 FORMAT
 INET_NTOA
 INET_ATON
 BIT_OR
 BIT_AND
 PASSWORD
 MD5
 LOAD_FILE
</pre> <h3>:common</h3>
<p>These are functions from other groups that are most commonly used.</p>

<pre> NOW
 COUNT
 AVG
 MIN
 MAX
 SUM
 DISTINCT
</pre> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;dave@urth.org&gt;</p>
