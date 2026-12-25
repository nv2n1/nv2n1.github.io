---

title: "ber_put_ostring(3)"
name: "ber_put_ostring"
section: "3"
letter: "b"
url: "/docs/linux/man/3-ber_put_ostring/"
description: "ber_alloc_t, ber_flush, ber_flush2, ber_printf, ber_put_int, ber_put_enum, ber_put_ostring, ber_put_string, ber_put_null, ber_put_boolean, ber_put_bitstring, ber_start_seq, ber_start_set, ber_put_seq, ber_put_set – OpenLDAP LBER simplified Basic Encoding Rules library routines for encoding"
---

<p>ber_alloc_t, ber_flush, ber_flush2, ber_printf, ber_put_int, ber_put_enum, ber_put_ostring, ber_put_string, ber_put_null, ber_put_boolean, ber_put_bitstring, ber_start_seq, ber_start_set, ber_put_seq, ber_put_set - OpenLDAP LBER simplified Basic Encoding Rules library routines for encoding</p> <h2>LIBRARY</h2>
<p>OpenLDAP LBER (liblber, -llber)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lber.h&gt;
BerElement *ber_alloc_t(int options);
int ber_flush(Sockbuf *sb, BerElement
    *ber, int freeit);
int ber_flush2(Sockbuf *sb, BerElement
    *ber, int freeit);
int ber_printf(BerElement *ber, const char
    *fmt, ...);
int ber_put_int(BerElement *ber, ber_int_t
    num, ber_tag_t tag);
int ber_put_enum(BerElement *ber, ber_int_t
    num, ber_tag_t tag);
int ber_put_ostring(BerElement *ber, const char
    *str, ber_len_t len, ber_tag_t
    tag);
int ber_put_string(BerElement *ber, const char
    *str, ber_tag_t tag);
int ber_put_null(BerElement *ber, ber_tag_t
    tag);
int ber_put_boolean(BerElement *ber, ber_int_t
    bool, ber_tag_t tag);
int ber_put_bitstring(BerElement *ber, const char
    *str, ber_len_t blen, ber_tag_t
    tag);
int ber_start_seq(BerElement *ber, ber_tag_t
    tag);
int ber_start_set(BerElement *ber, ber_tag_t
    tag);
int ber_put_seq(BerElement *ber);
int ber_put_set(BerElement *ber);</code></pre><h2>DESCRIPTION</h2>
<p>These routines provide a subroutine interface to a simplified implementation of the Basic Encoding Rules of ASN.1. The version of BER these routines support is the one defined for the LDAP protocol. The encoding rules are the same as BER, except that only definite form lengths are used, and bitstrings and octet strings are always encoded in primitive form. This man page describes the encoding routines in the lber library. See <b><a href="/docs/linux/man/3-lber-decode/">lber-decode</a></b>(3) for details on the corresponding decoding routines. Consult <b><a href="/docs/linux/man/3-lber-types/">lber-types</a></b>(3) for information about types, allocators, and deallocators.</p>
<p>Normally, the only routines that need to be called by an application are <b>ber_alloc_t</b>() to allocate a BER element for encoding, <b>ber_printf</b>() to do the actual encoding, and <b>ber_flush2</b>() to actually write the element. The other routines are provided for those applications that need more control than <b>ber_printf</b>() provides. In general, these routines return the length of the element encoded, or -1 if an error occurred.</p>
<p>The <b>ber_alloc_t</b>() routine is used to allocate a new BER element. It should be called with an argument of LBER_USE_DER.</p>
<p>The <b>ber_flush2</b>() routine is used to actually write the element to a socket (or file) descriptor, once it has been fully encoded (using <b>ber_printf</b>() and friends). See <b><a href="/docs/linux/man/3-lber-sockbuf/">lber-sockbuf</a></b>(3) for more details on the Sockbuf implementation of the <i>sb</i> parameter. If the <i>freeit</i> parameter is non-zero, the supplied <i>ber</i> will be freed. If <i>LBER_FLUSH_FREE_ON_SUCCESS</i> is used, the <i>ber</i> is only freed when successfully flushed, otherwise it is left intact; if <i>LBER_FLUSH_FREE_ON_ERROR</i> is used, the <i>ber</i> is only freed when an error occurs, otherwise it is left intact; if <i>LBER_FLUSH_FREE_ALWAYS</i> is used, the <i>ber</i> is freed anyway. This function differs from the original <b><a href="/docs/linux/man/3-ber_flush/">ber_flush</a></b>(3) function, whose behavior corresponds to that indicated for <i>LBER_FLUSH_FREE_ON_SUCCESS</i>. Note that in the future, the behavior of <b><a href="/docs/linux/man/3-ber_flush/">ber_flush</a></b>(3) with <i>freeit</i> non-zero might change into that of <b>ber_flush2</b>(3) with <i>freeit</i> set to <i>LBER_FLUSH_FREE_ALWAYS</i>.</p>
<p>The <b>ber_printf</b>() routine is used to encode a BER element in much the same way that <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) works. One important difference, though, is that some state information is kept with the <i>ber</i> parameter so that multiple calls can be made to <b>ber_printf</b>() to append things to the end of the BER element. <b>Ber_printf</b>() writes to <i>ber</i>, a pointer to a BerElement such as returned by <b>ber_alloc_t</b>(). It interprets and formats its arguments according to the format string <i>fmt</i>. The format string can contain the following characters:</p> <dl> 
<dt><b>b</b></dt> 
<dd>Boolean. An ber_int_t parameter should be supplied. A boolean element is output.</dd> 
<dt><b>e</b></dt> 
<dd>Enumeration. An ber_int_t parameter should be supplied. An enumeration element is output.</dd> 
<dt><b>i</b></dt> 
<dd>Integer. An ber_int_t parameter should be supplied. An integer element is output.</dd> 
<dt><b>B</b></dt> 
<dd>Bitstring. A char * pointer to the start of the bitstring is supplied, followed by the number of bits in the bitstring. A bitstring element is output.</dd> 
<dt><b>n</b></dt> 
<dd>Null. No parameter is required. A null element is output.</dd> 
<dt><b>o</b></dt> 
<dd>Octet string. A char * is supplied, followed by the length of the string pointed to. An octet string element is output.</dd> 
<dt><b>O</b></dt> 
<dd>Octet string. A struct berval * is supplied. An octet string element is output.</dd> 
<dt><b>s</b></dt> 
<dd>Octet string. A null-terminated string is supplied. An octet string element is output, not including the trailing NULL octet.</dd> 
<dt><b>t</b></dt> 
<dd>Tag. A ber_tag_t specifying the tag to give the next element is provided. This works across calls.</dd> 
<dt><b>v</b></dt> 
<dd>Several octet strings. A null-terminated array of char *'s is supplied. Note that a construct like '{v}' is required to get an actual SEQUENCE OF octet strings.</dd> 
<dt><b>V</b></dt> 
<dd>Several octet strings. A null-terminated array of struct berval *'s is supplied. Note that a construct like '{V}' is required to get an actual SEQUENCE OF octet strings.</dd> 
<dt><b>W</b></dt> 
<dd>Several octet strings. An array of struct berval's is supplied. The array is terminated by a struct berval with a NULL bv_val. Note that a construct like '{W}' is required to get an actual SEQUENCE OF octet strings.</dd> 
<dt><b>{</b></dt> 
<dd>Begin sequence. No parameter is required.</dd> 
<dt><b>}</b></dt> 
<dd>End sequence. No parameter is required.</dd> 
<dt><b>[</b></dt> 
<dd>Begin set. No parameter is required.</dd> 
<dt><b>]</b></dt> 
<dd>End set. No parameter is required.</dd>
</dl> <p>The <b>ber_put_int</b>() routine writes the integer element <i>num</i> to the BER element <i>ber</i>.</p>
<p>The <b>ber_put_enum</b>() routine writes the enumeration element <i>num</i> to the BER element <i>ber</i>.</p>
<p>The <b>ber_put_boolean</b>() routine writes the boolean value given by <i>bool</i> to the BER element.</p>
<p>The <b>ber_put_bitstring</b>() routine writes <i>blen</i> bits starting at <i>str</i> as a bitstring value to the given BER element. Note that <i>blen</i> is the length <i>in bits</i> of the bitstring.</p>
<p>The <b>ber_put_ostring</b>() routine writes <i>len</i> bytes starting at <i>str</i> to the BER element as an octet string.</p>
<p>The <b>ber_put_string</b>() routine writes the null-terminated string (minus the terminating ' ') to the BER element as an octet string.</p>
<p>The <b>ber_put_null</b>() routine writes a NULL element to the BER element.</p>
<p>The <b>ber_start_seq</b>() routine is used to start a sequence in the BER element. The <b>ber_start_set</b>() routine works similarly. The end of the sequence or set is marked by the nearest matching call to <b>ber_put_seq</b>() or <b>ber_put_set</b>(), respectively.</p> <h2>EXAMPLES</h2>
<p>Assuming the following variable declarations, and that the variables have been assigned appropriately, an lber encoding of the following ASN.1 object:</p>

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
<p>can be achieved like so:</p>

<pre>      int rc;
      ber_int_t    scope, ali, size, time, attrsonly;
      char   *dn, **attrs;
      BerElement *ber;
      /* ... fill in values ... */
      ber = ber_alloc_t( LBER_USE_DER );
      if ( ber == NULL ) {
              /* error */
      }
      rc = ber_printf( ber, &quot;{siiiib{v}}&quot;, dn, scope, ali,
          size, time, attrsonly, attrs );
      if( rc == -1 ) {
              /* error */
      } else {
              /* success */
      }</pre> <h2>ERRORS</h2>
<p>If an error occurs during encoding, generally these routines return -1.</p> <h2>NOTES</h2>
<p>The return values for all of these functions are declared in the &lt;lber.h&gt; header file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-lber-decode/">lber-decode</a></b>(3), <b><a href="/docs/linux/man/3-lber-memory/">lber-memory</a></b>(3), <b><a href="/docs/linux/man/3-lber-sockbuf/">lber-sockbuf</a></b>(3), <b><a href="/docs/linux/man/3-lber-types/">lber-types</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
