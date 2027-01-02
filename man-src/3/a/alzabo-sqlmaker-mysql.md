---
title: "Alzabo::SQLMaker::MySQL(3)"
name: "alzabo-sqlmaker-mysql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-sqlmaker-mysql/"
description: "Alzabo::SQLMaker::MySQL – Alzabo SQL making class for MySQL"
---

<p>Alzabo::SQLMaker::MySQL – Alzabo SQL making class for MySQL</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::SQLMaker;
  my $sql = Alzabo::SQLMaker-&gt;new( sql =&gt; 'MySQL' );</code></pre><h2>DESCRIPTION</h2>
<p>This class implementes MySQL-specific SQL creation. MySQL does not allow subselects. Any attempt to use a subselect (by passing an &quot;Alzabo::SQMaker&quot; object in as parameter to a method) will result in an &quot;Alzabo::Exception::SQL&quot; error.</p> <h2>METHODS</h2>
<p>Almost all of the functionality inherited from Alzabo::SQLMaker is used as is. The only overridden methods are &quot;limit()&quot; and &quot;get_limit()&quot;, as MySQL does allow for a &quot;LIMIT&quot; clause in its SQL.</p> <h2>EXPORTED SQL FUNCTIONS</h2>
<p>SQL may be imported by name or by tags. They take arguments as documented in the MySQL documentation (version 3.23.39). The functions (organized by tag) are:</p> <h3>:math</h3>
<pre> PI
 RAND
 MOD
 ROUND
 POW
 POWER
 ATAN2
 ABS
 SIGN
 FLOOR
 CEILING
 EXP
 LOG
 LOG10
 SQRT
 COS
 SIN
 TAN
 ACOS
 ASIN
 ATAN
 COT
 DEGREES
 RADIANS
 TRUNCATE
</pre> <h3>:string</h3>
<pre> CHAR
 POSITION
 INSTR
 LEFT
 RIGHT
 FIND_IN_SET
 REPEAT
 LEAST
 GREATEST
 CONCAT
 ELT
 FIELD
 MAKE_SET
 LOCATE
 SUBSTRING
 CONV
 LPAD
 RPAD
 MID
 SUBSTRING_INDEX
 REPLACE
 CONCAT_WS
 EXPORT_SET
 INSERT
 ASCII
 ORD
 BIN
 OCT
 HEX
 LENGTH
 OCTET_LENGTH
 CHAR_LENGTH
 CHARACTER_LENGTH
 TRIM
 LTRIM
 RTRIM
 SOUNDEX
 SPACE
 REVERSE
 LCASE
 LOWER
 UCASE
 UPPER
</pre> <h3>:datetime</h3>
<pre> CURDATE
 CURRENT_DATE
 CURTIME
 CURRENT_TIME
 NOW
 SYSDATE
 CURRENT_TIMESTAMP
 UNIX_TIMESTAMP
 WEEK
 PERIOD_ADD
 PERIOD_DIFF
 DATE_ADD
 DATE_SUB
 ADDDATE
 SUBDATE
 DATE_FORMAT
 TIME_FORMAT
 FROM_UNIXTIME
 DAYOFWEEK
 WEEKDAY
 DAYOFYEAR
 MONTH
 DAYNAME
 MONTHNAME
 QUARTER
 YEAR
 YEARWEEK
 HOUR
 MINUTE
 SECOND
 TO_DAYS
 FROM_DAYS
 SEC_TO_TIME
 TIME_TO_SEC
</pre> <h3>:aggregate</h3>
<p>These are functions which operate on an aggregate set of values all at once.</p>

<pre> COUNT
 AVG
 MIN
 MAX
 SUM
 STD
 STDDEV
</pre> <h3>:system</h3>
<p>These are functions which return information about the MySQL server.</p>

<pre> DATABASE
 USER
 SYSTEM_USER
 SESSION_USER
 VERSION
 CONNECTION_ID
 LAST_INSERT_ID
 GET_LOCK
 RELEASE_LOCK
 BENCHMARK
 MASTER_POS_WAIT
</pre> <h3>:control</h3>
<p>These are flow control functions:</p>

<pre> IFNULL
 NULLIF
 IF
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
</pre> <h3>:fulltext</h3>
<p>These are functions related to MySQL's fulltext searching capabilities.</p>

<pre> MATCH
 AGAINST
 IN_BOOLEAN_MODE
</pre>
<p>NOTE: In MySQL 4.0 and greater, it is possible to say that a search is in boolean mode in order to change how MySQL handles the argument given to AGAINST. This will not work with earlier versions.</p> <h3>:common</h3>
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
