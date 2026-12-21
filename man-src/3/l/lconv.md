---

title: "lconv(3)"
name: "lconv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lconv/"
description: "lconv – numeric formatting information"
---

<p>lconv – numeric formatting information</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale.h&gt;
struct lconv {                /* Values in the "C" locale: */
    char *decimal_point;      /* "." */
    char *thousands_sep;      /* "" */
    char *grouping;           /* "" */
    char *mon_decimal_point;  /* "" */
    char *mon_thousands_sep;  /* "" */
    char *mon_grouping;       /* "" */
    char *positive_sign;      /* "" */
    char *negative_sign;      /* "" */
    char *currency_symbol;    /* "" */
    char  frac_digits;        /* CHAR_MAX */
    char  p_cs_precedes;      /* CHAR_MAX */
    char  n_cs_precedes;      /* CHAR_MAX */
    char  p_sep_by_space;     /* CHAR_MAX */
    char  n_sep_by_space;     /* CHAR_MAX */
    char  p_sign_posn;        /* CHAR_MAX */
    char  n_sign_posn;        /* CHAR_MAX */
    char *int_curr_symbol;    /* "" */
    char  int_frac_digits;    /* CHAR_MAX */
    char  int_p_cs_precedes;  /* CHAR_MAX */
    char  int_n_cs_precedes;  /* CHAR_MAX */
    char  int_p_sep_by_space; /* CHAR_MAX */
    char  int_n_sep_by_space; /* CHAR_MAX */
    char  int_p_sign_posn;    /* CHAR_MAX */
    char  int_n_sign_posn;    /* CHAR_MAX */
};</code></pre><h2>DESCRIPTION</h2>
<p>Contains members related to the formatting of numeric values. In the &quot;C&quot; locale, its members have the values shown in the comments above.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><i>lconv</i></dt> 
<dd>SUSv1, POSIX.1-2001.</dd> 
<dt><i>.int_p_cs_precedes</i></dt> 
 
<dt><i>.int_n_cs_precedes</i></dt> 
 
<dt><i>.int_p_sep_by_space</i></dt> 
 
<dt><i>.int_n_sep_by_space</i></dt> 
 
<dt><i>.int_p_sign_posn</i></dt> 
 
<dt><i>.int_n_sign_posn</i></dt> 
<dd>POSIX.1-2001.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-localeconv/">localeconv</a></b>(3), <b><a href="/docs/linux/man/7-charsets/">charsets</a></b>(7), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>
