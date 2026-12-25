---
title: "create_collation(7)"
name: "create_collation"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_collation/"
description: "create_collation – define a new collation"
---

<p>CREATE_COLLATION – define a new collation</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE COLLATION [ IF NOT EXISTS ] name (
    [ LOCALE = locale, ]
    [ LC_COLLATE = lc_collate, ]
    [ LC_CTYPE = lc_ctype, ]
    [ PROVIDER = provider, ]
    [ DETERMINISTIC = boolean, ]
    [ RULES = rules, ]
    [ VERSION = version ]
)
CREATE COLLATION [ IF NOT EXISTS ] name FROM existing_collation</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE COLLATION</b> defines a new collation using the specified operating system locale settings, or by copying an existing collation.</p>
<p>To be able to create a collation, you must have CREATE privilege on the destination schema.</p> <h2>PARAMETERS</h2>
<p>IF NOT EXISTS</p>
<p>Do not throw an error if a collation with the same name already exists. A notice is issued in this case. Note that there is no guarantee that the existing collation is anything like the one that would have been created.</p>
<p><i>name</i></p>
<p>The name of the collation. The collation name can be schema-qualified. If it is not, the collation is defined in the current schema. The collation name must be unique within that schema. (The system catalogs can contain collations with the same name for other encodings, but these are ignored if the database encoding does not match.)</p>
<p><i>locale</i></p>
<p>The locale name for this collation. See Section 23.2.2.3.1 and Section 23.2.2.3.2 for details.</p><p>If <i>provider</i> is libc, this is a shortcut for setting LC_COLLATE and LC_CTYPE at once. If you specify <i>locale</i>, you cannot specify either of those parameters.</p>
<p>If <i>provider</i> is builtin, then <i>locale</i> must be specified and set to either C, C.UTF-8 or PG_UNICODE_FAST.</p> <p><i>lc_collate</i></p>
<p>If <i>provider</i> is libc, use the specified operating system locale for the LC_COLLATE locale category.</p>
<p><i>lc_ctype</i></p>
<p>If <i>provider</i> is libc, use the specified operating system locale for the LC_CTYPE locale category.</p>
<p><i>provider</i></p>
<p>Specifies the provider to use for locale services associated with this collation. Possible values are builtin, icu (if the server was built with ICU support) or libc. libc is the default. See Section 23.1.4 for details.</p>
<p>DETERMINISTIC</p>
<p>Specifies whether the collation should use deterministic comparisons. The default is true. A deterministic comparison considers strings that are not byte-wise equal to be unequal even if they are considered logically equal by the comparison. PostgreSQL breaks ties using a byte-wise comparison. Comparison that is not deterministic can make the collation be, say, case- or accent-insensitive. For that, you need to choose an appropriate LOCALE setting <i>and</i> set the collation to not deterministic here.</p><p>Nondeterministic collations are only supported with the ICU provider.</p> <p><i>rules</i></p>
<p>Specifies additional collation rules to customize the behavior of the collation. This is supported for ICU only. See Section 23.2.3.4 for details.</p>
<p><i>version</i></p>
<p>Specifies the version string to store with the collation. Normally, this should be omitted, which will cause the version to be computed from the actual version of the collation as provided by the operating system. This option is intended to be used by <b>pg_upgrade</b> for copying the version from an existing installation.</p><p>See also ALTER COLLATION (<b><a href="/docs/linux/man/7-alter_collation/">ALTER_COLLATION</a></b>(7)) for how to handle collation version mismatches.</p> <p><i>existing_collation</i></p>
<p>The name of an existing collation to copy. The new collation will have the same properties as the existing one, but it will be an independent object.</p> <h2>NOTES</h2>
<p><b>CREATE COLLATION</b> takes a SHARE ROW EXCLUSIVE lock, which is self-conflicting, on the pg_collation system catalog, so only one <b>CREATE COLLATION</b> command can run at a time.</p>
<p>Use <b>DROP COLLATION</b> to remove user-defined collations.</p>
<p>See Section 23.2.2.3 for more information on how to create collations.</p>
<p>When using the libc collation provider, the locale must be applicable to the current database encoding. See CREATE DATABASE (<b><a href="/docs/linux/man/7-create_database/">CREATE_DATABASE</a></b>(7)) for the precise rules.</p> <h2>EXAMPLES</h2>
<p>To create a collation from the operating system locale fr_FR.utf8 (assuming the current database encoding is UTF8):</p>
 <pre>CREATE COLLATION french (locale = 'fr_FR.utf8');</pre> <p>To create a collation using the ICU provider using German phone book sort order:</p>
 <pre>CREATE COLLATION german_phonebook (provider = icu, locale = 'de-u-co-phonebk');</pre> <p>To create a collation using the ICU provider, based on the root ICU locale, with custom rules:</p>
 <pre>CREATE COLLATION custom (provider = icu, locale = 'und', rules = '&amp;V &lt;&lt; w &lt;&lt;&lt; W');</pre> <p>See Section 23.2.3.4 for further details and examples on the rules syntax.</p>
<p>To create a collation from an existing collation:</p>
 <pre>CREATE COLLATION german FROM &quot;de_DE&quot;;</pre> <p>This can be convenient to be able to use operating-system-independent collation names in applications.</p> <h2>COMPATIBILITY</h2>
<p>There is a <b>CREATE COLLATION</b> statement in the SQL standard, but it is limited to copying an existing collation. The syntax to create a new collation is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>ALTER COLLATION (<b><a href="/docs/linux/man/7-alter_collation/">ALTER_COLLATION</a></b>(7)), DROP COLLATION (<b><a href="/docs/linux/man/7-drop_collation/">DROP_COLLATION</a></b>(7))</p>
