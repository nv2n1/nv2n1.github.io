---
title: "locale(3)"
name: "locale"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale/"
description: "locale – Perl pragma to use or avoid POSIX locales for built-in operations"
---

<p>locale – Perl pragma to use or avoid POSIX locales for built-in operations</p> <h2>SYNOPSIS</h2>
<pre><code> my @x1 = sort @y;      # Native-platform/Unicode code point sort order
 {
     use locale;
     my @x2 = sort @y;  # Locale-defined sort order
 }
 my @x3 = sort @y;      # Native-platform/Unicode code point sort order
                        # again
 # Parameters to the pragma are to work around deficiencies in locale
 # handling that have since been fixed, and hence these are likely no
 # longer useful
 use locale qw(:ctype :collate);    # Only use the locale for character
                                    # classification (\w, \d, etc.), and
                                    # for string comparison operations
                                    # like '$a le $b' and sorting.
 use locale ':not_characters';      # Use the locale for everything but
                                    # character classification and string
                                    # comparison operations
 use locale ':!numeric';            # Use the locale for everything but
                                    # numeric-related operations
 use locale ':not_numeric';         # Same
 no locale;             # Turn off locale handling for the remainder of
                        # the scope.</code></pre><h2>DESCRIPTION</h2>
<p>This pragma tells the compiler to enable (or disable) the use of POSIX locales for built-in operations (for example, &quot;LC_CTYPE&quot; for regular expressions, &quot;LC_COLLATE&quot; for string comparison, and &quot;LC_NUMERIC&quot; for number formatting). Each &quot;use locale&quot; or &quot;no locale&quot; affects statements to the end of the enclosing BLOCK.</p>
<p>The pragma is documented as part of perllocale.</p>
