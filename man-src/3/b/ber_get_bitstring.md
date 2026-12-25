---

title: "ber_get_bitstring(3)"
name: "ber_get_bitstring"
section: "3"
letter: "b"
url: "/docs/linux/man/3-ber_get_bitstring/"
description: "ber_get_next, ber_skip_tag, ber_peek_tag, ber_scanf, ber_get_int, ber_get_enum, ber_get_stringb, ber_get_stringa, ber_get_stringal, ber_get_stringbv, ber_get_null, ber_get_boolean, ber_get_bitstring, ber_first_element, ber_next_element – OpenLDAP LBER simplified Basic Encoding Rules library routines for decoding"
---

<p>ber_get_next, ber_skip_tag, ber_peek_tag, ber_scanf, ber_get_int, ber_get_enum, ber_get_stringb, ber_get_stringa, ber_get_stringal, ber_get_stringbv, ber_get_null, ber_get_boolean, ber_get_bitstring, ber_first_element, ber_next_element - OpenLDAP LBER simplified Basic Encoding Rules library routines for decoding</p> <h2>LIBRARY</h2>
<p>OpenLDAP LBER (liblber, -llber)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lber.h&gt;
ber_tag_t ber_get_next(Sockbuf *sb, ber_len_t
    *len, BerElement *ber);
ber_tag_t ber_skip_tag(BerElement *ber, ber_len_t
    *len);
ber_tag_t ber_peek_tag(BerElement *ber, ber_len_t
    *len);
ber_tag_t ber_scanf(BerElement *ber, const char
    *fmt, ...);
ber_tag_t ber_get_int(BerElement *ber, ber_int_t
    *num);
ber_tag_t ber_get_enum(BerElement *ber, ber_int_t
    *num);
ber_tag_t ber_get_stringb(BerElement *ber, char
    *buf, ber_len_t *len);
ber_tag_t ber_get_stringa(BerElement *ber, char
    **buf);
ber_tag_t ber_get_stringal(BerElement *ber,
    struct berval **bv);
ber_tag_t ber_get_stringbv(BerElement *ber,
    struct berval *bv, int alloc);
ber_tag_t ber_get_null(BerElement *ber);
ber_tag_t ber_get_boolean(BerElement *ber,
    ber_int_t *bool);
ber_tag_t ber_get_bitstringa(BerElement *ber,
    char **buf, ber_len_t *blen);
ber_tag_t ber_first_element(BerElement *ber,
    ber_len_t *len, char **cookie);
ber_tag_t ber_next_element(BerElement *ber,
    ber_len_t *len, const char *cookie);</code></pre><h2>DESCRIPTION</h2>
<p>These routines provide a subroutine interface to a simplified implementation of the Basic Encoding Rules of ASN.1. The version of BER these routines support is the one defined for the LDAP protocol. The encoding rules are the same as BER, except that only definite form lengths are used, and bitstrings and octet strings are always encoded in primitive form. This man page describes the decoding routines in the lber library. See <b><a href="/docs/linux/man/3-lber-encode/">lber-encode</a></b>(3) for details on the corresponding encoding routines. Consult <b><a href="/docs/linux/man/3-lber-types/">lber-types</a></b>(3) for information about types, allocators, and deallocators.</p>
<p>Normally, the only routines that need to be called by an application are <b>ber_get_next</b>() to get the next BER element and <b>ber_scanf</b>() to do the actual decoding. In some cases, <b>ber_peek_tag</b>() may also need to be called in normal usage. The other routines are provided for those applications that need more control than <b>ber_scanf</b>() provides. In general, these routines return the tag of the element decoded, or LBER_ERROR if an error occurred.</p>
<p>The <b>ber_get_next</b>() routine is used to read the next BER element from the given Sockbuf, <i>sb</i>. It strips off and returns the leading tag, strips off and returns the length of the entire element in <i>len</i>, and sets up <i>ber</i> for subsequent calls to <b>ber_scanf</b>() et al to decode the element. See <b><a href="/docs/linux/man/3-lber-sockbuf/">lber-sockbuf</a></b>(3) for details of the Sockbuf implementation of the <i>sb</i> parameter.</p>
<p>The <b>ber_scanf</b>() routine is used to decode a BER element in much the same way that <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3) works. It reads from <i>ber</i>, a pointer to a BerElement such as returned by <b>ber_get_next</b>(), interprets the bytes according to the format string <i>fmt</i>, and stores the results in its additional arguments. The format string contains conversion specifications which are used to direct the interpretation of the BER element. The format string can contain the following characters.</p> <dl> 
<dt><b>a</b></dt> 
<dd>Octet string. A char ** should be supplied. Memory is allocated, filled with the contents of the octet string, null-terminated, and returned in the parameter. The caller should free the returned string using <b>ber_memfree</b>().</dd> 
<dt><b>A</b></dt> 
<dd>Octet string. A variant of &quot;<b>a</b>&quot;. A char ** should be supplied. Memory is allocated, filled with the contents of the octet string, null-terminated, and returned in the parameter, unless a zero-length string would result; in that case, the arg is set to NULL. The caller should free the returned string using <b>ber_memfree</b>().</dd> 
<dt><b>s</b></dt> 
<dd>Octet string. A char * buffer should be supplied, followed by a pointer to a ber_len_t initialized to the size of the buffer. Upon return, the null-terminated octet string is put into the buffer, and the ber_len_t is set to the actual size of the octet string.</dd> 
<dt><b>O</b></dt> 
<dd>Octet string. A struct ber_val ** should be supplied, which upon return points to a dynamically allocated struct berval containing the octet string and its length. The caller should free the returned structure using <b>ber_bvfree</b>().</dd> 
<dt><b>o</b></dt> 
<dd>Octet string. A struct ber_val * should be supplied, which upon return contains the dynamically allocated octet string and its length. The caller should free the returned octet string using <b>ber_memfree</b>().</dd> 
<dt><b>m</b></dt> 
<dd>Octet string. A struct ber_val * should be supplied, which upon return contains the octet string and its length. The string resides in memory assigned to the BerElement, and must not be freed by the caller.</dd> 
<dt><b>b</b></dt> 
<dd>Boolean. A pointer to a ber_int_t should be supplied.</dd> 
<dt><b>e</b></dt> 
<dd>Enumeration. A pointer to a ber_int_t should be supplied.</dd> 
<dt><b>i</b></dt> 
<dd>Integer. A pointer to a ber_int_t should be supplied.</dd> 
<dt><b>B</b></dt> 
<dd>Bitstring. A char ** should be supplied which will point to the dynamically allocated bits, followed by a ber_len_t *, which will point to the length (in bits) of the bitstring returned.</dd> 
<dt><b>n</b></dt> 
<dd>Null. No parameter is required. The element is simply skipped if it is recognized.</dd> 
<dt><b>v</b></dt> 
<dd>Sequence of octet strings. A char *** should be supplied, which upon return points to a dynamically allocated null-terminated array of char *'s containing the octet strings. NULL is returned if the sequence is empty. The caller should free the returned array and octet strings using <b>ber_memvfree</b>().</dd> 
<dt><b>V</b></dt> 
<dd>Sequence of octet strings with lengths. A struct berval *** should be supplied, which upon return points to a dynamically allocated null-terminated array of struct berval *'s containing the octet strings and their lengths. NULL is returned if the sequence is empty. The caller should free the returned structures using <b>ber_bvecfree</b>().</dd> 
<dt><b>W</b></dt> 
<dd>Sequence of octet strings with lengths. A BerVarray * should be supplied, which upon return points to a dynamically allocated array of struct berval's containing the octet strings and their lengths. The array is terminated by a struct berval with a NULL bv_val string pointer. NULL is returned if the sequence is empty. The caller should free the returned structures using <b>ber_bvarray_free</b>().</dd> 
<dt><b>M</b></dt> 
<dd>Sequence of octet strings with lengths. This is a generalized form of the previous three formats. A void ** (ptr) should be supplied, followed by a ber_len_t * (len) and a ber_len_t (off). Upon return (ptr) will point to a dynamically allocated array whose elements are all of size (*len). A struct berval will be filled starting at offset (off) in each element. The strings in each struct berval reside in memory assigned to the BerElement and must not be freed by the caller. The array is terminated by a struct berval with a NULL bv_val string pointer. NULL is returned if the sequence is empty. The number of elements in the array is also stored in (*len) on return. The caller should free the returned array using <b>ber_memfree</b>().</dd> 
<dt><b>l</b></dt> 
<dd>Length of the next element. A pointer to a ber_len_t should be supplied.</dd> 
<dt><b>t</b></dt> 
<dd>Tag of the next element. A pointer to a ber_tag_t should be supplied.</dd> 
<dt><b>T</b></dt> 
<dd>Skip element and return its tag. A pointer to a ber_tag_t should be supplied.</dd> 
<dt><b>x</b></dt> 
<dd>Skip element. The next element is skipped.</dd> 
<dt><b>{</b></dt> 
<dd>Begin sequence. No parameter is required. The initial sequence tag and length are skipped.</dd> 
<dt><b>}</b></dt> 
<dd>End sequence. No parameter is required and no action is taken.</dd> 
<dt><b>[</b></dt> 
<dd>Begin set. No parameter is required. The initial set tag and length are skipped.</dd> 
<dt><b>]</b></dt> 
<dd>End set. No parameter is required and no action is taken.</dd>
</dl> <p>The <b>ber_get_int</b>() routine tries to interpret the next element as an integer, returning the result in <i>num</i>. The tag of whatever it finds is returned on success, LBER_ERROR (-1) on failure.</p>
<p>The <b>ber_get_stringb</b>() routine is used to read an octet string into a preallocated buffer. The <i>len</i> parameter should be initialized to the size of the buffer, and will contain the length of the octet string read upon return. The buffer should be big enough to take the octet string value plus a terminating NULL byte.</p>
<p>The <b>ber_get_stringa</b>() routine is used to dynamically allocate space into which an octet string is read. The caller should free the returned string using <b>ber_memfree().</b></p>
<p>The <b>ber_get_stringal</b>() routine is used to dynamically allocate space into which an octet string and its length are read. It takes a struct berval **, and returns the result in this parameter. The caller should free the returned structure using <b>ber_bvfree().</b></p>
<p>The <b>ber_get_stringbv</b>() routine is used to read an octet string and its length into the provided struct berval *. If the <i>alloc</i> parameter is zero, the string will reside in memory assigned to the BerElement, and must not be freed by the caller. If the <i>alloc</i> parameter is non-zero, the string will be copied into dynamically allocated space which should be returned using <b>ber_memfree</b>().</p>
<p>The <b>ber_get_null</b>() routine is used to read a NULL element. It returns the tag of the element it skips over.</p>
<p>The <b>ber_get_boolean</b>() routine is used to read a boolean value. It is called the same way that <b>ber_get_int</b>() is called.</p>
<p>The <b>ber_get_enum</b>() routine is used to read a enumeration value. It is called the same way that <b>ber_get_int</b>() is called.</p>
<p>The <b>ber_get_bitstringa</b>() routine is used to read a bitstring value. It takes a char ** which will hold the dynamically allocated bits, followed by an ber_len_t *, which will point to the length (in bits) of the bitstring returned. The caller should free the returned string using <b>ber_memfree</b>().</p>
<p>The <b>ber_first_element</b>() routine is used to return the tag and length of the first element in a set or sequence. It also returns in <i>cookie</i> a magic cookie parameter that should be passed to subsequent calls to ber_next_element(), which returns similar information.</p> <h2>EXAMPLES</h2>
<p>Assume the variable <i>ber</i> contains a lightweight BER encoding of the following ASN.1 object:</p>

<pre>      AlmostASearchRequest := SEQUENCE {
          baseObject      DistinguishedName,
          scope           ENUMERATED {
              baseObject    (0),
              singleLevel   (1),
              wholeSubtree  (2)
          },
          derefAliases    ENUMERATED {
              neverDerefaliases   (0),
              derefInSearching    (1),
              derefFindingBaseObj (2),
              alwaysDerefAliases  (3)
          },
          sizelimit       INTEGER (0 .. 65535),
          timelimit       INTEGER (0 .. 65535),
          attrsOnly       BOOLEAN,
          attributes      SEQUENCE OF AttributeType
      }</pre>
<p>The element can be decoded using <b>ber_scanf</b>() as follows.</p>

<pre>      ber_int_t    scope, deref, size, time, attrsonly;
      char   *dn, **attrs;
      ber_tag_t tag;
      tag = ber_scanf( ber, &quot;{aeeiib{v}}&quot;,
          &amp;dn, &amp;scope, &amp;deref,
          &amp;size, &amp;time, &amp;attrsonly, &amp;attrs );
      if( tag == LBER_ERROR ) {
              /* error */
      } else {
              /* success */
      }
      ber_memfree( dn );
      ber_memvfree( attrs );</pre> <h2>ERRORS</h2>
<p>If an error occurs during decoding, generally these routines return LBER_ERROR ((ber_tag_t)-1).</p> <h2>NOTES</h2>
<p>The return values for all of these functions are declared in the <b>&lt;lber.h&gt;</b> header file. Some routines may dynamically allocate memory which must be freed by the caller using supplied deallocation routines.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-lber-encode/">lber-encode</a></b>(3), <b><a href="/docs/linux/man/3-lber-memory/">lber-memory</a></b>(3), <b><a href="/docs/linux/man/3-lber-sockbuf/">lber-sockbuf</a></b>(3), <b><a href="/docs/linux/man/3-lber-types/">lber-types</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
