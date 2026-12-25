---
title: "show(7)"
name: "show"
section: "7"
letter: "s"
url: "/docs/linux/man/7-show/"
description: "show – show the value of a run-time parameter"
---

<p>SHOW – show the value of a run-time parameter</p> <h2>SYNOPSIS</h2>
<pre><code>SHOW name
SHOW ALL</code></pre><h2>DESCRIPTION</h2>
<p><b>SHOW</b> will display the current setting of run-time parameters. These variables can be set using the <b>SET</b> statement, by editing the postgresql.conf configuration file, through the <b>PGOPTIONS</b> environmental variable (when using libpq or a libpq-based application), or through command-line flags when starting the <b>postgres</b> server. See Chapter 19 for details.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of a run-time parameter. Available parameters are documented in Chapter 19 and on the <b><a href="/docs/linux/man/7-set/">SET</a></b>(7) reference page. In addition, there are a few parameters that can be shown but not set:</p><p>SERVER_VERSION</p>
<p>Shows the server's version number.</p>
<p>SERVER_ENCODING</p>
<p>Shows the server-side character set encoding. At present, this parameter can be shown but not set, because the encoding is determined at database creation time.</p>
<p>IS_SUPERUSER</p>
<p>True if the current role has superuser privileges.</p> <p>ALL</p>
<p>Show the values of all configuration parameters, with descriptions.</p> <h2>NOTES</h2>
<p>The function <b>current_setting</b> produces equivalent output; see Section 9.28.1. Also, the pg_settings system view produces the same information.</p> <h2>EXAMPLES</h2>
<p>Show the current setting of the parameter <i>DateStyle</i>:</p>
 <pre>SHOW DateStyle;
 DateStyle
-----------
 ISO, MDY
(1 row)</pre> <p>Show the current setting of the parameter <i>geqo</i>:</p>
 <pre>SHOW geqo;
 geqo
------
 on
(1 row)</pre> <p>Show all settings:</p>
 <pre>SHOW ALL;
            name         | setting |                description
-------------------------+---------+-------------------------------------------------
 allow_system_table_mods | off     | Allows modifications of the structure of ...
    .
    .
    .
 xmloption               | content | Sets whether XML data in implicit parsing ...
 zero_damaged_pages      | off     | Continues processing past damaged page headers.
(196 rows)</pre> <h2>COMPATIBILITY</h2>
<p>The <b>SHOW</b> command is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-set/">SET</a></b>(7), <b><a href="/docs/linux/man/7-reset/">RESET</a></b>(7)</p>
