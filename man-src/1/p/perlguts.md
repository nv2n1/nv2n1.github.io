---

title: "perlguts(1)"
name: "perlguts"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlguts/"
description: "perlguts – Introduction to the Perl API"
---

<p>perlguts – Introduction to the Perl API</p> <h2>DESCRIPTION</h2>
<p>This document attempts to describe how to use the Perl API, as well as to provide some info on the basic workings of the Perl core. It is far from complete and probably contains many errors. Please refer any questions or comments to the author below.</p> <h2>Variables</h2> <h3>Datatypes</h3>
<p>Perl has three typedefs that handle Perl's three main data types:</p>

<pre>    SV  Scalar Value
    AV  Array Value
    HV  Hash Value
</pre>
<p>Each typedef has specific routines that manipulate the various data types.</p> <h3>What is an &quot;IV&quot;?</h3>
<p>Perl uses a special typedef IV which is a simple signed integer type that is guaranteed to be large enough to hold a pointer, but may be larger, depending on how perl is Configured. Additionally, there is the UV, which is simply an unsigned IV.</p>
<p>Perl also uses several special typedefs to declare variables to hold integers of (at least) a given size. Use I8, I16, I32, and I64 to declare a signed integer variable which has at least as many bits as the number in its name. These all evaluate to the native C type that is closest to the given number of bits, but no smaller than that number. For example, on many platforms, a &quot;short&quot; is 16 bits long, and if so, I16 will evaluate to a &quot;short&quot;. But on platforms where a &quot;short&quot; isn't exactly 16 bits, Perl will use the smallest type that contains 16 bits or more.</p>
<p>U8, U16, U32, and U64 are to declare the corresponding unsigned integer types.</p>
<p>If the platform doesn't support 64-bit integers, both I64 and U64 will be undefined. Use IV and UV to declare the largest practicable, and &quot;&quot;WIDEST_UTYPE&quot; in perlapi&quot; for the absolute maximum unsigned, but which may not be usable in all circumstances.</p>
<p>A numeric constant can be specified with &quot;&quot;INT16_C&quot;&quot; in perlapi, &quot;&quot;UINTMAX_C&quot;&quot; in perlapi, and similar.</p> <h3>Working with SVs</h3>
<p>An SV can be created and loaded with one command. There are five types of values that can be loaded: an integer value (IV), an unsigned integer value (UV), a double (NV), a string (PV), and another scalar (SV). (&quot;PV&quot; stands for &quot;Pointer Value&quot;. You might think that it is misnamed because it is described as pointing only to strings. However, it is possible to have it point to other things. For example, it could point to an array of UVs. But, using it for non-strings requires care, as the underlying assumption of much of the internals is that PVs are just for strings. Often, for example, a trailing &quot;NUL&quot; is tacked on automatically. The non-string use is documented only in this paragraph.)</p>
<p>There are more than a few routines that create and initialize SVs, with new ones occasionally added. These are all documented in &quot;SV Handling&quot; in perlapi; each one's name begins with &quot;newSV&quot;. Here are the basic ones:</p>

<pre>    SV*  newSVbool(boolean_value);
    SV*  newSViv(IV);
    SV*  newSVuv(UV);
    SV*  newSVnv(double);
    SV*  newSVpv(const char*, STRLEN);
    SV*  newSVpvf_nocontext(const char * const pat, ...)
    SV*  newSVpvn(const char*, STRLEN);
    SV*  newSVpvs(&quot;literal string&quot;)
    SV*  newSVpvz(STRLEN)
    SV*  newSVsv(SV*);
</pre>
<p>&quot;STRLEN&quot; is an integer type (&quot;Size_t&quot;, usually defined as &quot;size_t&quot; in <i>config.h</i>) guaranteed to be large enough to represent the size of any string that perl can handle.</p>
<p>&quot;literal string&quot; is a string enclosed in double quote characters, and the created SV is of string type (a PV), initialized to contain a copy of the literal string parameter. newSVpvs(&quot;&quot;) creates an SV containing an empty (zero-length) string and returns a pointer to it.</p>
<p>&quot;newSVpvz&quot; is like newSVpvs(&quot;&quot;), but it reserves the number of bytes specified by its parameter for future growth, without having to reallocate memory. It is useful in situations where you don't know what the string eventually will be, but you have a pretty good idea of its eventual minimum size.</p>
<p>In the case of an SV requiring more complex initialization, you can create an empty SV with newSV(len). If &quot;len&quot; is 0 an empty SV of type NULL is returned, else an SV of type PV is returned with len + 1 (for the &quot;NUL&quot;) bytes of storage allocated, accessible via SvPVX. In both cases the SV has the undef value.</p>

<pre>    SV *sv = newSV(0);   /* no storage allocated  */
    SV *sv = newSV(10);  /* 10 (+1) bytes of uninitialised storage
                          * allocated */
</pre>
<p>To change the value of an <i>already-existing</i> SV, these are the basic routines (with more specified in &quot;SV Handling&quot; in perlapi):</p>

<pre>    void  sv_setbool(SV*, bool);
    void  sv_setiv(SV*, IV);
    void  sv_setuv(SV*, UV);
    void  sv_setnv(SV*, double);
    void  sv_setpv(SV*, const char*);
    void  sv_setpvn(SV*, const char*, STRLEN)
    void  sv_setpvf(SV*, const char*, ...);
    void  sv_vsetpvfn(SV*, const char*, STRLEN, va_list *,
                                        SV **, Size_t, bool *);
    void  sv_setsv(SV*, SV*);
</pre>
<p>Notice that you can choose to specify the length of the string to be assigned by using &quot;sv_setpvn&quot;, &quot;newSVpvn&quot;, or &quot;newSVpv&quot;, or you may allow Perl to calculate the length by using &quot;sv_setpv&quot; or by specifying 0 as the second argument to &quot;newSVpv&quot;. Be warned, though, that Perl will determine the string's length by using &quot;strlen&quot;, which depends on the string terminating with a &quot;NUL&quot; character, and not otherwise containing NULs.</p>
<p>The arguments of &quot;sv_setpvf&quot; are processed like &quot;sprintf&quot;, and the formatted output becomes the value.</p>
<p>&quot;sv_vsetpvfn&quot; is an analogue of &quot;vsprintf&quot;, but it allows you to specify either a pointer to a variable argument list or the address and length of an array of SVs. The last argument points to a boolean; on return, if that boolean is true, then locale-specific information has been used to format the string, and the string's contents are therefore untrustworthy (see perlsec). This pointer may be NULL if that information is not important. Note that this function requires you to specify the length of the format.</p>
<p>The &quot;sv_set*()&quot; functions are not generic enough to operate on values that have &quot;magic&quot;. See &quot;Magic Virtual Tables&quot; later in this document.</p>
<p>All SVs that contain strings should be terminated with a &quot;NUL&quot; character. If it is not &quot;NUL&quot;-terminated there is a risk of core dumps and corruptions from code which passes the string to C functions or system calls which expect a &quot;NUL&quot;-terminated string. Perl's own functions typically add a trailing &quot;NUL&quot; for this reason. Nevertheless, you should be very careful when you pass a string stored in an SV to a C function or system call.</p>
<p>To access the actual value that an SV points to, Perl's API exposes several macros that coerce the actual scalar type into an IV, UV, double, or string:</p>
<ul> <li>SvIV(SV*) (&quot;IV&quot;) and SvUV(SV*) (&quot;UV&quot;)</li> <li>SvNV(SV*) (&quot;double&quot;)</li> <li>Strings are a bit complicated:</li>
</ul> <ul> <li>Byte string: &quot;SvPVbyte(SV*, STRLEN len)&quot; or SvPVbyte_nolen(SV*) <p>If the Perl string is &quot;\xff\xff&quot;, then this returns a 2-byte &quot;char*&quot;.</p> <p>This is suitable for Perl strings that represent bytes.</p> </li> <li>UTF-8 string: &quot;SvPVutf8(SV*, STRLEN len)&quot; or SvPVutf8_nolen(SV*) <p>If the Perl string is &quot;\xff\xff&quot;, then this returns a 4-byte &quot;char*&quot;.</p> <p>This is suitable for Perl strings that represent characters.</p> <p><b>CAVEAT</b>: That &quot;char*&quot; will be encoded via Perl's internal UTF-8 variant, which means that if the SV contains non-Unicode code points (e.g., 0x110000), then the result may contain extensions over valid UTF-8. See &quot;is_strict_utf8_string&quot; in perlapi for some methods Perl gives you to check the UTF-8 validity of these macros' returns.</p> </li> <li>You can also use &quot;SvPV(SV*, STRLEN len)&quot; or SvPV_nolen(SV*) to fetch the SV's raw internal buffer. This is tricky, though; if your Perl string is &quot;\xff\xff&quot;, then depending on the SV's internal encoding you might get back a 2-byte <b>OR</b> a 4-byte &quot;char*&quot;. Moreover, if it's the 4-byte string, that could come from either Perl &quot;\xff\xff&quot; stored UTF-8 encoded, or Perl &quot;\xc3\xbf\xc3\xbf&quot; stored as raw octets. To differentiate between these you <b>MUST</b> look up the SV's UTF8 bit (cf. &quot;SvUTF8&quot;) to know whether the source Perl string is 2 characters (&quot;SvUTF8&quot; would be on) or 4 characters (&quot;SvUTF8&quot; would be off). <p><b>IMPORTANT:</b> Use of &quot;SvPV&quot;, &quot;SvPV_nolen&quot;, or similarly-named macros <i>without</i> looking up the SV's UTF8 bit is almost certainly a bug if non-ASCII input is allowed.</p> <p>When the UTF8 bit is on, the same <b>CAVEAT</b> about UTF-8 validity applies here as for &quot;SvPVutf8&quot;.</p> </li>
</ul> <p>(See &quot;How do I pass a Perl string to a C library?&quot; for more details.)</p>
<p>In &quot;SvPVbyte&quot;, &quot;SvPVutf8&quot;, and &quot;SvPV&quot;, the length of the &quot;char*&quot; returned is placed into the variable &quot;len&quot; (these are macros, so you do <i>not</i> use &amp;len). If you do not care what the length of the data is, use &quot;SvPVbyte_nolen&quot;, &quot;SvPVutf8_nolen&quot;, or &quot;SvPV_nolen&quot; instead. The global variable &quot;PL_na&quot; can also be given to &quot;SvPVbyte&quot;/&quot;SvPVutf8&quot;/&quot;SvPV&quot; in this case. But that can be quite inefficient because &quot;PL_na&quot; must be accessed in thread-local storage in threaded Perl. In any case, remember that Perl allows arbitrary strings of data that may both contain NULs and might not be terminated by a &quot;NUL&quot;.</p>
<p>Also remember that C doesn't allow you to safely say &quot;foo(SvPVbyte(s, len), len);&quot;. It might work with your compiler, but it won't work for everyone. Break this sort of statement up into separate assignments:</p>

<pre>    SV *s;
    STRLEN len;
    char *ptr;
    ptr = SvPVbyte(s, len);
    foo(ptr, len);
</pre> <p>If you want to know if the scalar value is TRUE, you can use:</p>

<pre>    SvTRUE(SV*)
</pre>
<p>Although Perl will automatically grow strings for you, if you need to force Perl to allocate more memory for your SV, you can use the macro</p>

<pre>    SvGROW(SV*, STRLEN newlen)
</pre>
<p>which will determine if more memory needs to be allocated. If so, it will call the function &quot;sv_grow&quot;. Note that &quot;SvGROW&quot; can only increase, not decrease, the allocated memory of an SV and that it does not automatically add space for the trailing &quot;NUL&quot; byte (perl's own string functions typically do &quot;SvGROW(sv, len + 1)&quot;).</p>
<p>If you want to write to an existing SV's buffer and set its value to a string, use <b>SvPVbyte_force()</b> or one of its variants to force the SV to be a PV. This will remove any of various types of non-stringness from the SV while preserving the content of the SV in the PV. This can be used, for example, to append data from an API function to a buffer without extra copying:</p>

<pre>    (void)SvPVbyte_force(sv, len);
    s = SvGROW(sv, len + needlen + 1);
    /* something that modifies up to needlen bytes at s+len, but
       modifies newlen bytes
         eg. newlen = read(fd, s + len, needlen);
       ignoring errors for these examples
     */
    s[len + newlen] = '\0';
    SvCUR_set(sv, len + newlen);
    SvUTF8_off(sv);
    SvSETMAGIC(sv);
</pre>
<p>If you already have the data in memory or if you want to keep your code simple, you can use one of the sv_cat*() variants, such as <b>sv_catpvn()</b>. If you want to insert anywhere in the string you can use <b>sv_insert()</b> or <b>sv_insert_flags()</b>.</p>
<p>If you don't need the existing content of the SV, you can avoid some copying with:</p>

<pre>    SvPVCLEAR(sv);
    s = SvGROW(sv, needlen + 1);
    /* something that modifies up to needlen bytes at s, but modifies
       newlen bytes
         eg. newlen = read(fd, s, needlen);
     */
    s[newlen] = '\0';
    SvCUR_set(sv, newlen);
    SvPOK_only(sv); /* also clears SVf_UTF8 */
    SvSETMAGIC(sv);
</pre>
<p>Again, if you already have the data in memory or want to avoid the complexity of the above, you can use <b>sv_setpvn()</b>.</p>
<p>If you have a buffer allocated with <b>Newx()</b> and want to set that as the SV's value, you can use <b>sv_usepvn_flags()</b>. That has some requirements if you want to avoid perl re-allocating the buffer to fit the trailing NUL:</p>

<pre>   Newx(buf, somesize+1, char);
   /* ... fill in buf ... */
   buf[somesize] = '\0';
   sv_usepvn_flags(sv, buf, somesize, SV_SMAGIC | SV_HAS_TRAILING_NUL);
   /* buf now belongs to perl, don't release it */
</pre>
<p>If you have an SV and want to know what kind of data Perl thinks is stored in it, you can use the following macros to check the type of SV you have.</p>

<pre>    SvIOK(SV*)
    SvNOK(SV*)
    SvPOK(SV*)
</pre>
<p>Be aware that retrieving the numeric value of an SV can set IOK or NOK on that SV, even when the SV started as a string. Prior to Perl 5.36.0 retrieving the string value of an integer could set POK, but this can no longer occur. From 5.36.0 this can be used to distinguish the original representation of an SV and is intended to make life simpler for serializers:</p>

<pre>    /* references handled elsewhere */
    if (SvIsBOOL(sv)) {
        /* originally boolean */
        ...
    }
    else if (SvPOK(sv)) {
        /* originally a string */
        ...
    }
    else if (SvNIOK(sv)) {
        /* originally numeric */
        ...
    }
    else {
        /* something special or undef */
    }
</pre>
<p>You can get and set the current length of the string stored in an SV with the following macros:</p>

<pre>    SvCUR(SV*)
    SvCUR_set(SV*, I32 val)
</pre>
<p>You can also get a pointer to the end of the string stored in the SV with the macro:</p>

<pre>    SvEND(SV*)
</pre>
<p>But note that these last three macros are valid only if SvPOK() is true.</p>
<p>If you want to append something to the end of string stored in an &quot;SV*&quot;, you can use the following functions:</p>

<pre>    void  sv_catpv(SV*, const char*);
    void  sv_catpvn(SV*, const char*, STRLEN);
    void  sv_catpvf(SV*, const char*, ...);
    void  sv_vcatpvfn(SV*, const char*, STRLEN, va_list *, SV **,
                                                             I32, bool);
    void  sv_catsv(SV*, SV*);
</pre>
<p>The first function calculates the length of the string to be appended by using &quot;strlen&quot;. In the second, you specify the length of the string yourself. The third function processes its arguments like &quot;sprintf&quot; and appends the formatted output. The fourth function works like &quot;vsprintf&quot;. You can specify the address and length of an array of SVs instead of the va_list argument. The fifth function extends the string stored in the first SV with the string stored in the second SV. It also forces the second SV to be interpreted as a string.</p>
<p>The &quot;sv_cat*()&quot; functions are not generic enough to operate on values that have &quot;magic&quot;. See &quot;Magic Virtual Tables&quot; later in this document.</p>
<p>If you know the name of a scalar variable, you can get a pointer to its SV by using the following:</p>

<pre>    SV*  get_sv(&quot;package::varname&quot;, 0);
</pre>
<p>This returns NULL if the variable does not exist.</p>
<p>If you want to know if this variable (or any other SV) is actually &quot;defined&quot;, you can call:</p>

<pre>    SvOK(SV*)
</pre>
<p>The scalar &quot;undef&quot; value is stored in an SV instance called &quot;PL_sv_undef&quot;.</p>
<p>Its address can be used whenever an &quot;SV*&quot; is needed. Make sure that you don't try to compare a random sv with &amp;PL_sv_undef. For example when interfacing Perl code, it'll work correctly for:</p>

<pre>  foo(undef);
</pre>
<p>But won't work when called as:</p>

<pre>  $x = undef;
  foo($x);
</pre>
<p>So to repeat always use <b>SvOK()</b> to check whether an sv is defined.</p>
<p>Also you have to be careful when using &amp;PL_sv_undef as a value in AVs or HVs (see &quot;AVs, HVs and undefined values&quot;).</p>
<p>There are also the two values &quot;PL_sv_yes&quot; and &quot;PL_sv_no&quot;, which contain boolean TRUE and FALSE values, respectively. Like &quot;PL_sv_undef&quot;, their addresses can be used whenever an &quot;SV*&quot; is needed.</p>
<p>Do not be fooled into thinking that &quot;(SV *) 0&quot; is the same as &amp;PL_sv_undef. Take this code:</p>

<pre>    SV* sv = (SV*) 0;
    if (I-am-to-return-a-real-value) {
            sv = sv_2mortal(newSViv(42));
    }
    sv_setsv(ST(0), sv);
</pre>
<p>This code tries to return a new SV (which contains the value 42) if it should return a real value, or undef otherwise. Instead it has returned a NULL pointer which, somewhere down the line, will cause a segmentation violation, bus error, or just weird results. Change the zero to &amp;PL_sv_undef in the first line and all will be well.</p>
<p>To free an SV that you've created, call SvREFCNT_dec(SV*). Normally this call is not necessary (see &quot;Reference Counts and Mortality&quot;).</p> <h3>Offsets</h3>
<p>Perl provides the function &quot;sv_chop&quot; to efficiently remove characters from the beginning of a string; you give it an SV and a pointer to somewhere inside the PV, and it discards everything before the pointer. The efficiency comes by means of a little hack: instead of actually removing the characters, &quot;sv_chop&quot; sets the flag &quot;OOK&quot; (offset OK) to signal to other functions that the offset hack is in effect, and it moves the PV pointer (called &quot;SvPVX&quot;) forward by the number of bytes chopped off, and adjusts &quot;SvCUR&quot; and &quot;SvLEN&quot; accordingly. (A portion of the space between the old and new PV pointers is used to store the count of chopped bytes.)</p>
<p>Hence, at this point, the start of the buffer that we allocated lives at &quot;SvPVX(sv) - SvIV(sv)&quot; in memory and the PV pointer is pointing into the middle of this allocated storage.</p>
<p>This is best demonstrated by example. Normally copy-on-write will prevent the substitution from operator from using this hack, but if you can craft a string for which copy-on-write is not possible, you can see it in play. In the current implementation, the final byte of a string buffer is used as a copy-on-write reference count. If the buffer is not big enough, then copy-on-write is skipped. First have a look at an empty string:</p>

<pre>  % ./perl -Ilib -MDevel::Peek -le '$a=&quot;&quot;; $a .= &quot;&quot;; Dump $a'
  SV = PV(0x7ffb7c008a70) at 0x7ffb7c030390
    REFCNT = 1
    FLAGS = (POK,pPOK)
    PV = 0x7ffb7bc05b50 &quot;&quot;\0
    CUR = 0
    LEN = 10
</pre>
<p>Notice here the LEN is 10. (It may differ on your platform.) Extend the length of the string to one less than 10, and do a substitution:</p>

<pre> % ./perl -Ilib -MDevel::Peek -le '$a=&quot;&quot;; $a.=&quot;123456789&quot;; $a=~s/.//; \
                                                            Dump($a)'
 SV = PV(0x7ffa04008a70) at 0x7ffa04030390
   REFCNT = 1
   FLAGS = (POK,OOK,pPOK)
   OFFSET = 1
   PV = 0x7ffa03c05b61 ( &quot;\1&quot; . ) &quot;23456789&quot;\0
   CUR = 8
   LEN = 9
</pre>
<p>Here the number of bytes chopped off (1) is shown next as the OFFSET. The portion of the string between the &quot;real&quot; and the &quot;fake&quot; beginnings is shown in parentheses, and the values of &quot;SvCUR&quot; and &quot;SvLEN&quot; reflect the fake beginning, not the real one. (The first character of the string buffer happens to have changed to &quot;\1&quot; here, not &quot;1&quot;, because the current implementation stores the offset count in the string buffer. This is subject to change.)</p>
<p>Something similar to the offset hack is performed on AVs to enable efficient shifting and splicing off the beginning of the array; while &quot;AvARRAY&quot; points to the first element in the array that is visible from Perl, &quot;AvALLOC&quot; points to the real start of the C array. These are usually the same, but a &quot;shift&quot; operation can be carried out by increasing &quot;AvARRAY&quot; by one and decreasing &quot;AvFILL&quot; and &quot;AvMAX&quot;. Again, the location of the real start of the C array only comes into play when freeing the array. See &quot;av_shift&quot; in <i>av.c</i>.</p> <h3>What's Really Stored in an SV?</h3>
<p>Recall that the usual method of determining the type of scalar you have is to use &quot;Sv*OK&quot; macros. Because a scalar can be both a number and a string, usually these macros will always return TRUE and calling the &quot;Sv*V&quot; macros will do the appropriate conversion of string to integer/double or integer/double to string.</p>
<p>If you <i>really</i> need to know if you have an integer, double, or string pointer in an SV, you can use the following three macros instead:</p>

<pre>    SvIOKp(SV*)
    SvNOKp(SV*)
    SvPOKp(SV*)
</pre>
<p>These will tell you if you truly have an integer, double, or string pointer stored in your SV. The &quot;p&quot; stands for private.</p>
<p>There are various ways in which the private and public flags may differ. For example, in perl 5.16 and earlier a tied SV may have a valid underlying value in the IV slot (so SvIOKp is true), but the data should be accessed via the FETCH routine rather than directly, so SvIOK is false. (In perl 5.18 onwards, tied scalars use the flags the same way as untied scalars.) Another is when numeric conversion has occurred and precision has been lost: only the private flag is set on 'lossy' values. So when an NV is converted to an IV with loss, SvIOKp, SvNOKp and SvNOK will be set, while SvIOK won't be.</p>
<p>In general, though, it's best to use the &quot;Sv*V&quot; macros.</p> <h3>Read-Only Values</h3>
<p>In Perl 5.16 and earlier, copy-on-write (see the next section) shared a flag bit with read-only scalars. So the only way to test whether &quot;sv_setsv&quot;, etc., will raise a &quot;Modification of a read-only value&quot; error in those versions is:</p>

<pre>    SvREADONLY(sv) &amp;&amp; !SvIsCOW(sv)
</pre>
<p>Under Perl 5.18 and later, SvREADONLY only applies to read-only variables, and, under 5.20, copy-on-write scalars can also be read-only, so the above check is incorrect. You just want:</p>

<pre>    SvREADONLY(sv)
</pre>
<p>If you need to do this check often, define your own macro like this:</p>

<pre>    #if PERL_VERSION &gt;= 18
    # define SvTRULYREADONLY(sv) SvREADONLY(sv)
    #else
    # define SvTRULYREADONLY(sv) (SvREADONLY(sv) &amp;&amp; !SvIsCOW(sv))
    #endif
</pre>
<p>Or better yet, read about THINKFIRST macros below.</p> <h3>Copy on Write</h3>
<p>Perl implements a copy-on-write (COW) mechanism for scalars, in which string copies are not immediately made when requested, but are deferred until made necessary by one or the other scalar changing. This is mostly transparent, but one must take care not to modify string buffers that are shared by multiple SVs.</p>
<p>You can test whether an SV is using copy-on-write with SvIsCOW(sv).</p>
<p>You can force an SV to make its own copy of its string buffer by calling sv_force_normal(sv) or SvPV_force_nolen(sv).</p>
<p>If you want to make the SV drop its string buffer, use &quot;sv_force_normal_flags(sv, SV_COW_DROP_PV)&quot; or simply &quot;sv_setsv(sv, NULL)&quot;.</p>
<p>All of these functions will croak on read-only scalars (see the previous section for more on those).</p>
<p>To test that your code is behaving correctly and not modifying COW buffers, on systems that support <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) (e.g. Unix, Linux, BSDs, macOS) you can configure perl with &quot;-Accflags=-DPERL_DEBUG_READONLY_COW&quot; and it will turn buffer violations into crashes. You will find it to be marvellously slow, so you may want to skip perl's own tests.</p> <h3>THINKFIRST before writing to a string buffer</h3>
<p>You are more likely to (and usually <i>should</i>) see the SvTHINKFIRST(sv) macro used to check whether an SV is ready to be written to, as this is a combined single check to see if the SV:</p>
<ul> <li>Points to a COW buffer</li> <li>Is READONLY</li> <li>Contains a reference</li> <li>Has some relevant magic assigned</li>
</ul>
<p>Two related macros can be used to perform those checks and, if required, also perform some action:</p>
<ul> <li>SV_CHECK_THINKFIRST(sv) calls sv_force_normal(sv) to copy the string buffer, turning it into a mutable string.</li> <li>SV_CHECK_THINKFIRST_COW_DROP(sv) calls &quot;sv_force_normal_flags(sv, SV_COW_DROP_PV)&quot; which drops any string buffer pointed to by &quot;sv&quot;. This is usually used to avoid copying any COW string to a new buffer, prior to writing some completely new string to &quot;sv&quot;.</li>
</ul> <h3>Working with AVs</h3>
<p>There are two main, longstanding ways to create and load an AV. The first method creates an empty AV:</p>

<pre>    AV*  newAV();
</pre>
<p>The second method both creates the AV and initially populates it with SVs:</p>

<pre>    AV*  av_make(SSize_t num, SV **ptr);
</pre>
<p>The second argument points to an array containing &quot;num&quot; &quot;SV*&quot;'s. Once the AV has been created, the SVs can be destroyed, if so desired.</p>
<p>Perl v5.36 added two new ways to create an AV and allocate a SV** array without populating it. These are more efficient than a <b>newAV()</b> followed by an <b>av_extend()</b>.</p>

<pre>    /* Creates but does not initialize (Zero) the SV** array */
    AV *av = newAV_alloc_x(1);
    /* Creates and does initialize (Zero) the SV** array */
    AV *av = newAV_alloc_xz(1);
</pre>
<p>The numerical argument refers to the number of array elements to allocate, not an array index, and must be &gt;0. The first form must only ever be used when all elements will be initialized before any read occurs. Reading a non-initialized SV* - i.e. treating a random memory address as a SV* - is a serious bug.</p>
<p>Once the AV has been created, the following operations are possible on it:</p>

<pre>    void  av_push(AV*, SV*);
    SV*   av_pop(AV*);
    SV*   av_shift(AV*);
    void  av_unshift(AV*, SSize_t num);
</pre>
<p>These should be familiar operations, with the exception of &quot;av_unshift&quot;. This routine adds &quot;num&quot; elements at the front of the array with the &quot;undef&quot; value. You must then use &quot;av_store&quot; (described below) to assign values to these new elements.</p>
<p>Here are some other functions:</p>

<pre>    Size_t  av_count(AV*);
    SSize_t av_top_index(AV*);
    SV**    av_fetch(AV*, SSize_t key, I32 lval);
    SV**    av_store(AV*, SSize_t key, SV* val);
</pre>
<p>&quot;av_count&quot; returns the number of elements in the array (including any empty slots (undefined ones) that are intermixed with filled-in ones). The &quot;av_top_index&quot; function returns the highest index value in an array (just like $#array in Perl). If the array is empty, -1 is returned. It is always equal to &quot;av_count() - 1&quot;. The &quot;av_fetch&quot; function returns the value at index &quot;key&quot;, but if &quot;lval&quot; is non-zero, then &quot;av_fetch&quot; will store an undef value at that index. The &quot;av_store&quot; function stores the value &quot;val&quot; at index &quot;key&quot;, and does not increment the reference count of &quot;val&quot;. Thus the caller is responsible for taking care of that, and if &quot;av_store&quot; returns NULL, the caller will have to decrement the reference count to avoid a memory leak. Note that &quot;av_fetch&quot; and &quot;av_store&quot; both return &quot;SV**&quot;'s, not &quot;SV*&quot;'s as their return value.</p>
<p>A few more:</p>

<pre>    void  av_clear(AV*);
    void  av_undef(AV*);
    void  av_extend(AV*, SSize_t key);
</pre>
<p>The &quot;av_clear&quot; function deletes all the elements in the AV* array, but does not actually delete the array itself. The &quot;av_undef&quot; function will delete all the elements in the array plus the array itself. The &quot;av_extend&quot; function extends the array so that it contains at least &quot;key+1&quot; elements. If &quot;key+1&quot; is less than the currently allocated length of the array, then nothing is done.</p>
<p>If you know the name of an array variable, you can get a pointer to its AV by using the following:</p>

<pre>    AV*  get_av(&quot;package::varname&quot;, 0);
</pre>
<p>This returns NULL if the variable does not exist.</p>
<p>See &quot;Understanding the Magic of Tied Hashes and Arrays&quot; for more information on how to use the array access functions on tied arrays.</p>
<p><i>More efficient working with new or vanilla AVs</i></p>
<p>Perl v5.36 and v5.38 introduced streamlined, inlined versions of some functions:</p>
<ul> <li>&quot;av_store_simple&quot;</li> <li>&quot;av_fetch_simple&quot;</li> <li>&quot;av_push_simple&quot;</li>
</ul>
<p>These are drop-in replacements, but can only be used on straightforward AVs that meet the following criteria:</p>
<ul> <li>are not magical</li> <li>are not readonly</li> <li>are &quot;real&quot; AVs (see next section)</li> <li>have an av_top_index value &gt; -2</li>
</ul>
<p>AVs created using newAV(), &quot;av_make&quot;, &quot;newAV_alloc_x&quot;, and &quot;newAV_alloc_xz&quot; are all compatible at the time of creation. It is only if they are declared readonly or unreal, have magic attached, or are otherwise configured unusually that they will stop being compatible.</p>
<p>Note that some interpreter functions may attach magic to an AV as part of normal operations. It is therefore safest, unless you are sure of the lifecycle of an AV, to only use these new functions close to the point of AV creation.</p>
<p><i>Real AVs - and those that are not</i></p>
<p>The standard or typical AV is sometime referred to as being a &quot;real&quot; AV, a state that can be checked for with the &quot;AvREAL&quot; macro. What this state basically signifies is that:</p>
<ul> <li>Every accessible element in the array is either initialized but empty or contains a pointer to a live SV.</li> <li>When a SV* is assigned to an array element, the reference count on the SV is incremented. Conversely, when the element is unset, or assigned a different SV*, the reference count of the expelled SV is decremented.</li>
</ul>
<p>&quot;Fake&quot; AVs are intended for specific, limited use cases only. Use outside of core perl is strongly discouraged.</p>
<p>For example, the interpreter's argument stack is implemented as an AV, but it is not &quot;AvREAL&quot;. Its elements were historically not reference counted, which gives rise to the &quot;stack-not-refcounted&quot; class of bugs when SVs are freed during the execution of a statement but still needed later in that statement. Efforts are currently underway to move to a refcounted stack to fix this class of bugs: see the &quot;Reference-counted argument stack&quot; section in this document.</p>
<p>A &quot;fake&quot; AV can be converted into a &quot;real&quot; AV by &quot;av_reify&quot;. Conversion must occur if the AV has the &quot;SVpav_REIFY&quot; flag set, which can be checked for using the AvREIFY() macro. Trying to store a SV* into, or delete from, an AV usually involves an AvREIFY() check and conversion if needed.</p>
<p>See comments in <i>av.h</i> and the functions in <i>av.c</i> if you really want to know more.</p> <h3>Working with HVs</h3>
<p>To create an HV, you use the following routine:</p>

<pre>    HV*  newHV();
</pre>
<p>Once the HV has been created, the following operations are possible on it:</p>

<pre>    SV**  hv_store(HV*, const char* key, U32 klen, SV* val, U32 hash);
    SV**  hv_fetch(HV*, const char* key, U32 klen, I32 lval);
</pre>
<p>The &quot;klen&quot; parameter is the length of the key being passed in (Note that you cannot pass 0 in as a value of &quot;klen&quot; to tell Perl to measure the length of the key). The &quot;val&quot; argument contains the SV pointer to the scalar being stored, and &quot;hash&quot; is the precomputed hash value (zero if you want &quot;hv_store&quot; to calculate it for you). The &quot;lval&quot; parameter indicates whether this fetch is actually a part of a store operation, in which case a new undefined value will be added to the HV with the supplied key and &quot;hv_fetch&quot; will return as if the value had already existed.</p>
<p>Remember that &quot;hv_store&quot; and &quot;hv_fetch&quot; return &quot;SV**&quot;'s and not just &quot;SV*&quot;. To access the scalar value, you must first dereference the return value. However, you should check to make sure that the return value is not NULL before dereferencing it.</p>
<p>The first of these two functions checks if a hash table entry exists, and the second deletes it.</p>

<pre>    bool  hv_exists(HV*, const char* key, U32 klen);
    SV*   hv_delete(HV*, const char* key, U32 klen, I32 flags);
</pre>
<p>If &quot;flags&quot; does not include the &quot;G_DISCARD&quot; flag then &quot;hv_delete&quot; will create and return a mortal copy of the deleted value.</p>
<p>And more miscellaneous functions:</p>

<pre>    void   hv_clear(HV*);
    void   hv_undef(HV*);
</pre>
<p>Like their AV counterparts, &quot;hv_clear&quot; deletes all the entries in the hash table but does not actually delete the hash table. The &quot;hv_undef&quot; deletes both the entries and the hash table itself.</p>
<p>Perl keeps the actual data in a linked list of structures with a typedef of HE. These contain the actual key and value pointers (plus extra administrative overhead). The key is a string pointer; the value is an &quot;SV*&quot;. However, once you have an &quot;HE*&quot;, to get the actual key and value, use the routines specified below.</p>

<pre>    I32    hv_iterinit(HV*);
            /* Prepares starting point to traverse hash table */
    HE*    hv_iternext(HV*);
            /* Get the next entry, and return a pointer to a
               structure that has both the key and value */
    char*  hv_iterkey(HE* entry, I32* retlen);
            /* Get the key from an HE structure and also return
               the length of the key string */
    SV*    hv_iterval(HV*, HE* entry);
            /* Return an SV pointer to the value of the HE
               structure */
    SV*    hv_iternextsv(HV*, char** key, I32* retlen);
            /* This convenience routine combines hv_iternext,
               hv_iterkey, and hv_iterval.  The key and retlen
               arguments are return values for the key and its
               length.  The value is returned in the SV* argument */
</pre>
<p>If you know the name of a hash variable, you can get a pointer to its HV by using the following:</p>

<pre>    HV*  get_hv(&quot;package::varname&quot;, 0);
</pre>
<p>This returns NULL if the variable does not exist.</p>
<p>The hash algorithm is defined in the &quot;PERL_HASH&quot; macro:</p>

<pre>    PERL_HASH(hash, key, klen)
</pre>
<p>The exact implementation of this macro varies by architecture and version of perl, and the return value may change per invocation, so the value is only valid for the duration of a single perl process.</p>
<p>See &quot;Understanding the Magic of Tied Hashes and Arrays&quot; for more information on how to use the hash access functions on tied hashes.</p> <h3>Hash API Extensions</h3>
<p>Beginning with version 5.004, the following functions are also supported:</p>

<pre>    HE*     hv_fetch_ent  (HV* tb, SV* key, I32 lval, U32 hash);
    HE*     hv_store_ent  (HV* tb, SV* key, SV* val, U32 hash);
    bool    hv_exists_ent (HV* tb, SV* key, U32 hash);
    SV*     hv_delete_ent (HV* tb, SV* key, I32 flags, U32 hash);
    SV*     hv_iterkeysv  (HE* entry);
</pre>
<p>Note that these functions take &quot;SV*&quot; keys, which simplifies writing of extension code that deals with hash structures. These functions also allow passing of &quot;SV*&quot; keys to &quot;tie&quot; functions without forcing you to stringify the keys (unlike the previous set of functions).</p>
<p>They also return and accept whole hash entries (&quot;HE*&quot;), making their use more efficient (since the hash number for a particular string doesn't have to be recomputed every time). See perlapi for detailed descriptions.</p>
<p>The following macros must always be used to access the contents of hash entries. Note that the arguments to these macros must be simple variables, since they may get evaluated more than once. See perlapi for detailed descriptions of these macros.</p>

<pre>    HePV(HE* he, STRLEN len)
    HeVAL(HE* he)
    HeHASH(HE* he)
    HeSVKEY(HE* he)
    HeSVKEY_force(HE* he)
    HeSVKEY_set(HE* he, SV* sv)
</pre>
<p>These two lower level macros are defined, but must only be used when dealing with keys that are not &quot;SV*&quot;s:</p>

<pre>    HeKEY(HE* he)
    HeKLEN(HE* he)
</pre>
<p>Note that both &quot;hv_store&quot; and &quot;hv_store_ent&quot; do not increment the reference count of the stored &quot;val&quot;, which is the caller's responsibility. If these functions return a NULL value, the caller will usually have to decrement the reference count of &quot;val&quot; to avoid a memory leak.</p> <h3>AVs, HVs and undefined values</h3>
<p>Sometimes you have to store undefined values in AVs or HVs. Although this may be a rare case, it can be tricky. That's because you're used to using &amp;PL_sv_undef if you need an undefined SV.</p>
<p>For example, intuition tells you that this XS code:</p>

<pre>    AV *av = newAV();
    av_store( av, 0, &amp;PL_sv_undef );
</pre>
<p>is equivalent to this Perl code:</p>

<pre>    my @av;
    $av[0] = undef;
</pre>
<p>Unfortunately, this isn't true. In perl 5.18 and earlier, AVs use &amp;PL_sv_undef as a marker for indicating that an array element has not yet been initialized. Thus, &quot;exists $av[0]&quot; would be true for the above Perl code, but false for the array generated by the XS code. In perl 5.20, storing &amp;PL_sv_undef will create a read-only element, because the scalar &amp;PL_sv_undef itself is stored, not a copy.</p>
<p>Similar problems can occur when storing &amp;PL_sv_undef in HVs:</p>

<pre>    hv_store( hv, &quot;key&quot;, 3, &amp;PL_sv_undef, 0 );
</pre>
<p>This will indeed make the value &quot;undef&quot;, but if you try to modify the value of &quot;key&quot;, you'll get the following error:</p>

<pre>    Modification of non-creatable hash value attempted
</pre>
<p>In perl 5.8.0, &amp;PL_sv_undef was also used to mark placeholders in restricted hashes. This caused such hash entries not to appear when iterating over the hash or when checking for the keys with the &quot;hv_exists&quot; function.</p>
<p>You can run into similar problems when you store &amp;PL_sv_yes or &amp;PL_sv_no into AVs or HVs. Trying to modify such elements will give you the following error:</p>

<pre>    Modification of a read-only value attempted
</pre>
<p>To make a long story short, you can use the special variables &amp;PL_sv_undef, &amp;PL_sv_yes and &amp;PL_sv_no with AVs and HVs, but you have to make sure you know what you're doing.</p>
<p>Generally, if you want to store an undefined value in an AV or HV, you should not use &amp;PL_sv_undef, but rather create a new undefined value using the &quot;newSV&quot; function, for example:</p>

<pre>    av_store( av, 42, newSV(0) );
    hv_store( hv, &quot;foo&quot;, 3, newSV(0), 0 );
</pre> <h3>References</h3>
<p>References are a special type of scalar that point to other data types (including other references).</p>
<p>To create a reference, use either of the following functions:</p>

<pre>    SV* newRV_inc((SV*) thing);
    SV* newRV_noinc((SV*) thing);
</pre>
<p>The &quot;thing&quot; argument can be any of an &quot;SV*&quot;, &quot;AV*&quot;, or &quot;HV*&quot;. The functions are identical except that &quot;newRV_inc&quot; increments the reference count of the &quot;thing&quot;, while &quot;newRV_noinc&quot; does not. For historical reasons, &quot;newRV&quot; is a synonym for &quot;newRV_inc&quot;.</p>
<p>Once you have a reference, you can use the following macro to dereference the reference:</p>

<pre>    SvRV(SV*)
</pre>
<p>then call the appropriate routines, casting the returned &quot;SV*&quot; to either an &quot;AV*&quot; or &quot;HV*&quot;, if required.</p>
<p>To determine if an SV is a reference, you can use the following macro:</p>

<pre>    SvROK(SV*)
</pre>
<p>To discover what type of value the reference refers to, use the following macro and then check the return value.</p>

<pre>    SvTYPE(SvRV(SV*))
</pre>
<p>The most useful types that will be returned are:</p>

<pre>    SVt_PVAV    Array
    SVt_PVHV    Hash
    SVt_PVCV    Code
    SVt_PVGV    Glob (possibly a file handle)
</pre>
<p>Any numerical value returned which is less than SVt_PVAV will be a scalar of some form.</p>
<p>See &quot;svtype&quot; in perlapi for more details.</p> <h3>Blessed References and Class Objects</h3>
<p>References are also used to support object-oriented programming. In perl's OO lexicon, an object is simply a reference that has been blessed into a package (or class). Once blessed, the programmer may now use the reference to access the various methods in the class.</p>
<p>A reference can be blessed into a package with the following function:</p>

<pre>    SV* sv_bless(SV* sv, HV* stash);
</pre>
<p>The &quot;sv&quot; argument must be a reference value. The &quot;stash&quot; argument specifies which class the reference will belong to. See &quot;Stashes and Globs&quot; for information on converting class names into stashes.</p>
<p>/* Still under construction */</p>
<p>The following function upgrades rv to reference if not already one. Creates a new SV for rv to point to. If &quot;classname&quot; is non-null, the SV is blessed into the specified class. SV is returned.</p>

<pre>        SV* newSVrv(SV* rv, const char* classname);
</pre>
<p>The following three functions copy integer, unsigned integer or double into an SV whose reference is &quot;rv&quot;. SV is blessed if &quot;classname&quot; is non-null.</p>

<pre>        SV* sv_setref_iv(SV* rv, const char* classname, IV iv);
        SV* sv_setref_uv(SV* rv, const char* classname, UV uv);
        SV* sv_setref_nv(SV* rv, const char* classname, NV iv);
</pre>
<p>The following function copies the pointer value (<i>the address, not the</i> <i>string!</i>) into an SV whose reference is rv. SV is blessed if &quot;classname&quot; is non-null.</p>

<pre>        SV* sv_setref_pv(SV* rv, const char* classname, void* pv);
</pre>
<p>The following function copies a string into an SV whose reference is &quot;rv&quot;. Set length to 0 to let Perl calculate the string length. SV is blessed if &quot;classname&quot; is non-null.</p>

<pre>    SV* sv_setref_pvn(SV* rv, const char* classname, char* pv,
                                                         STRLEN length);
</pre>
<p>The following function tests whether the SV is blessed into the specified class. It does not check inheritance relationships.</p>

<pre>        int  sv_isa(SV* sv, const char* name);
</pre>
<p>The following function tests whether the SV is a reference to a blessed object.</p>

<pre>        int  sv_isobject(SV* sv);
</pre>
<p>The following function tests whether the SV is derived from the specified class. SV can be either a reference to a blessed object or a string containing a class name. This is the function implementing the &quot;UNIVERSAL::isa&quot; functionality.</p>

<pre>        bool sv_derived_from(SV* sv, const char* name);
</pre>
<p>To check if you've got an object derived from a specific class you have to write:</p>

<pre>        if (sv_isobject(sv) &amp;&amp; sv_derived_from(sv, class)) { ... }
</pre> <h3>Creating New Variables</h3>
<p>To create a new Perl variable with an undef value which can be accessed from your Perl script, use the following routines, depending on the variable type.</p>

<pre>    SV*  get_sv(&quot;package::varname&quot;, GV_ADD);
    AV*  get_av(&quot;package::varname&quot;, GV_ADD);
    HV*  get_hv(&quot;package::varname&quot;, GV_ADD);
</pre>
<p>Notice the use of GV_ADD as the second parameter. The new variable can now be set, using the routines appropriate to the data type.</p>
<p>There are additional macros whose values may be bitwise OR'ed with the &quot;GV_ADD&quot; argument to enable certain extra features. Those bits are:</p>
<dl> 
<dt>GV_ADDMULTI</dt> 
<dd>Marks the variable as multiply defined, thus preventing the:  <pre>  Name &lt;varname&gt; used only once: possible typo
    </pre> <p>warning.</p> </dd> 
<dt>GV_ADDWARN</dt> 
<dd>Issues the warning:  <pre>  Had to create &lt;varname&gt; unexpectedly
    </pre> <p>if the variable did not exist before the function was called.</p> </dd>
</dl>
<p>If you do not specify a package name, the variable is created in the current package.</p> <h3>Reference Counts and Mortality</h3>
<p>Perl uses a reference count-driven garbage collection mechanism. SVs, AVs, or HVs (xV for short in the following) start their life with a reference count of 1. If the reference count of an xV ever drops to 0, then it will be destroyed and its memory made available for reuse. At the most basic internal level, reference counts can be manipulated with the following macros:</p>

<pre>    int SvREFCNT(SV* sv);
    SV* SvREFCNT_inc(SV* sv);
    void SvREFCNT_dec(SV* sv);
</pre>
<p>(There are also suffixed versions of the increment and decrement macros, for situations where the full generality of these basic macros can be exchanged for some performance.)</p>
<p>However, the way a programmer should think about references is not so much in terms of the bare reference count, but in terms of <i>ownership</i> of references. A reference to an xV can be owned by any of a variety of entities: another xV, the Perl interpreter, an XS data structure, a piece of running code, or a dynamic scope. An xV generally does not know what entities own the references to it; it only knows how many references there are, which is the reference count.</p>
<p>To correctly maintain reference counts, it is essential to keep track of what references the XS code is manipulating. The programmer should always know where a reference has come from and who owns it, and be aware of any creation or destruction of references, and any transfers of ownership. Because ownership isn't represented explicitly in the xV data structures, only the reference count need be actually maintained by the code, and that means that this understanding of ownership is not actually evident in the code. For example, transferring ownership of a reference from one owner to another doesn't change the reference count at all, so may be achieved with no actual code. (The transferring code doesn't touch the referenced object, but does need to ensure that the former owner knows that it no longer owns the reference, and that the new owner knows that it now does.)</p>
<p>An xV that is visible at the Perl level should not become unreferenced and thus be destroyed. Normally, an object will only become unreferenced when it is no longer visible, often by the same means that makes it invisible. For example, a Perl reference value (RV) owns a reference to its referent, so if the RV is overwritten that reference gets destroyed, and the no-longer-reachable referent may be destroyed as a result.</p>
<p>Many functions have some kind of reference manipulation as part of their purpose. Sometimes this is documented in terms of ownership of references, and sometimes it is (less helpfully) documented in terms of changes to reference counts. For example, the <b>newRV_inc()</b> function is documented to create a new RV (with reference count 1) and increment the reference count of the referent that was supplied by the caller. This is best understood as creating a new reference to the referent, which is owned by the created RV, and returning to the caller ownership of the sole reference to the RV. The <b>newRV_noinc()</b> function instead does not increment the reference count of the referent, but the RV nevertheless ends up owning a reference to the referent. It is therefore implied that the caller of newRV_noinc() is relinquishing a reference to the referent, making this conceptually a more complicated operation even though it does less to the data structures.</p>
<p>For example, imagine you want to return a reference from an XSUB function. Inside the XSUB routine, you create an SV which initially has just a single reference, owned by the XSUB routine. This reference needs to be disposed of before the routine is complete, otherwise it will leak, preventing the SV from ever being destroyed. So to create an RV referencing the SV, it is most convenient to pass the SV to newRV_noinc(), which consumes that reference. Now the XSUB routine no longer owns a reference to the SV, but does own a reference to the RV, which in turn owns a reference to the SV. The ownership of the reference to the RV is then transferred by the process of returning the RV from the XSUB.</p>
<p>There are some convenience functions available that can help with the destruction of xVs. These functions introduce the concept of &quot;mortality&quot;. Much documentation speaks of an xV itself being mortal, but this is misleading. It is really <i>a reference to</i> an xV that is mortal, and it is possible for there to be more than one mortal reference to a single xV. For a reference to be mortal means that it is owned by the temps stack, one of perl's many internal stacks, which will destroy that reference &quot;a short time later&quot;. Usually the &quot;short time later&quot; is the end of the current Perl statement. However, it gets more complicated around dynamic scopes: there can be multiple sets of mortal references hanging around at the same time, with different death dates. Internally, the actual determinant for when mortal xV references are destroyed depends on two macros, SAVETMPS and FREETMPS. See perlcall and perlxs and &quot;Temporaries Stack&quot; below for more details on these macros.</p>
<p>Mortal references are mainly used for xVs that are placed on perl's main stack. The stack is problematic for reference tracking, because it contains a lot of xV references, but doesn't own those references: they are not counted. Currently, there are many bugs resulting from xVs being destroyed while referenced by the stack, because the stack's uncounted references aren't enough to keep the xVs alive. So when putting an (uncounted) reference on the stack, it is vitally important to ensure that there will be a counted reference to the same xV that will last at least as long as the uncounted reference. But it's also important that that counted reference be cleaned up at an appropriate time, and not unduly prolong the xV's life. For there to be a mortal reference is often the best way to satisfy this requirement, especially if the xV was created especially to be put on the stack and would otherwise be unreferenced.</p>
<p>To create a mortal reference, use the functions:</p>

<pre>    SV*  sv_newmortal()
    SV*  sv_mortalcopy(SV*)
    SV*  sv_2mortal(SV*)
</pre>
<p>sv_newmortal() creates an SV (with the undefined value) whose sole reference is mortal. sv_mortalcopy() creates an xV whose value is a copy of a supplied xV and whose sole reference is mortal. sv_2mortal() mortalises an existing xV reference: it transfers ownership of a reference from the caller to the temps stack. Because &quot;sv_newmortal&quot; gives the new SV no value, it must normally be given one via &quot;sv_setpv&quot;, &quot;sv_setiv&quot;, etc. :</p>

<pre>    SV *tmp = sv_newmortal();
    sv_setiv(tmp, an_integer);
</pre>
<p>As that is multiple C statements it is quite common so see this idiom instead:</p>

<pre>    SV *tmp = sv_2mortal(newSViv(an_integer));
</pre>
<p>The mortal routines are not just for SVs; AVs and HVs can be made mortal by passing their address (type-casted to &quot;SV*&quot;) to the &quot;sv_2mortal&quot; or &quot;sv_mortalcopy&quot; routines.</p> <h3>Stashes and Globs</h3>
<p>A <b>stash</b> is a hash that contains all variables that are defined within a package. Each key of the stash is a symbol name (shared by all the different types of objects that have the same name), and each value in the hash table is a GV (Glob Value). This GV in turn contains references to the various objects of that name, including (but not limited to) the following:</p>

<pre>    Scalar Value
    Array Value
    Hash Value
    I/O Handle
    Format
    Subroutine
</pre>
<p>There is a single stash called &quot;PL_defstash&quot; that holds the items that exist in the &quot;main&quot; package. To get at the items in other packages, append the string &quot;::&quot; to the package name. The items in the &quot;Foo&quot; package are in the stash &quot;Foo::&quot; in PL_defstash. The items in the &quot;Bar::Baz&quot; package are in the stash &quot;Baz::&quot; in &quot;Bar::&quot;'s stash.</p>
<p>To get the stash pointer for a particular package, use the function:</p>

<pre>    HV*  gv_stashpv(const char* name, I32 flags)
    HV*  gv_stashsv(SV*, I32 flags)
</pre>
<p>The first function takes a literal string, the second uses the string stored in the SV. Remember that a stash is just a hash table, so you get back an &quot;HV*&quot;. The &quot;flags&quot; flag will create a new package if it is set to GV_ADD.</p>
<p>The name that &quot;gv_stash*v&quot; wants is the name of the package whose symbol table you want. The default package is called &quot;main&quot;. If you have multiply nested packages, pass their names to &quot;gv_stash*v&quot;, separated by &quot;::&quot; as in the Perl language itself.</p>
<p>Alternately, if you have an SV that is a blessed reference, you can find out the stash pointer by using:</p>

<pre>    HV*  SvSTASH(SvRV(SV*));
</pre>
<p>then use the following to get the package name itself:</p>

<pre>    char*  HvNAME(HV* stash);
</pre>
<p>If you need to bless or re-bless an object you can use the following function:</p>

<pre>    SV*  sv_bless(SV*, HV* stash)
</pre>
<p>where the first argument, an &quot;SV*&quot;, must be a reference, and the second argument is a stash. The returned &quot;SV*&quot; can now be used in the same way as any other SV.</p>
<p>For more information on references and blessings, consult perlref.</p> <h3>I/O Handles</h3>
<p>Like AVs and HVs, IO objects are another type of non-scalar SV which may contain input and output PerlIO objects or a &quot;DIR *&quot; from <b>opendir()</b>.</p>
<p>You can create a new IO object:</p>

<pre>    IO*  newIO();
</pre>
<p>Unlike other SVs, a new IO object is automatically blessed into the IO::File class.</p>
<p>The IO object contains an input and output PerlIO handle:</p>

<pre>  PerlIO *IoIFP(IO *io);
  PerlIO *IoOFP(IO *io);
</pre>
<p>Typically if the IO object has been opened on a file, the input handle is always present, but the output handle is only present if the file is open for output. For a file, if both are present they will be the same PerlIO object.</p>
<p>Distinct input and output PerlIO objects are created for sockets and character devices.</p>
<p>The IO object also contains other data associated with Perl I/O handles:</p>

<pre>  IV IoLINES(io);                /* $. */
  IV IoPAGE(io);                 /* $% */
  IV IoPAGE_LEN(io);             /* $= */
  IV IoLINES_LEFT(io);           /* $- */
  char *IoTOP_NAME(io);          /* $^ */
  GV *IoTOP_GV(io);              /* $^ */
  char *IoFMT_NAME(io);          /* $~ */
  GV *IoFMT_GV(io);              /* $~ */
  char *IoBOTTOM_NAME(io);
  GV *IoBOTTOM_GV(io);
  char IoTYPE(io);
  U8 IoFLAGS(io);
</pre>
<p>Most of these are involved with formats.</p>
<p><b>IoFLAGs()</b> may contain a combination of flags, the most interesting of which are &quot;IOf_FLUSH&quot; ($|) for autoflush and &quot;IOf_UNTAINT&quot;, settable with IO::Handle's <b>untaint()</b> method.</p>
<p>The IO object may also contain a directory handle:</p>

<pre>  DIR *IoDIRP(io);
</pre>
<p>suitable for use with <b>PerlDir_read()</b> etc.</p>
<p>All of these accessors macros are lvalues, there are no distinct _set() macros to modify the members of the IO object.</p> <h3>Double-Typed SVs</h3>
<p>Scalar variables normally contain only one type of value, an integer, double, pointer, or reference. Perl will automatically convert the actual scalar data from the stored type into the requested type.</p>
<p>Some scalar variables contain more than one type of scalar data. For example, the variable $! contains either the numeric value of &quot;errno&quot; or its string equivalent from either &quot;strerror&quot; or &quot;sys_errlist[]&quot;.</p>
<p>To force multiple data values into an SV, you must do two things: use the &quot;sv_set*v&quot; routines to add the additional scalar type, then set a flag so that Perl will believe it contains more than one type of data. The four macros to set the flags are:</p>

<pre>        SvIOK_on
        SvNOK_on
        SvPOK_on
        SvROK_on
</pre>
<p>The particular macro you must use depends on which &quot;sv_set*v&quot; routine you called first. This is because every &quot;sv_set*v&quot; routine turns on only the bit for the particular type of data being set, and turns off all the rest.</p>
<p>For example, to create a new Perl variable called &quot;dberror&quot; that contains both the numeric and descriptive string error values, you could use the following code:</p>

<pre>    extern int  dberror;
    extern char *dberror_list;
    SV* sv = get_sv(&quot;dberror&quot;, GV_ADD);
    sv_setiv(sv, (IV) dberror);
    sv_setpv(sv, dberror_list[dberror]);
    SvIOK_on(sv);
</pre>
<p>If the order of &quot;sv_setiv&quot; and &quot;sv_setpv&quot; had been reversed, then the macro &quot;SvPOK_on&quot; would need to be called instead of &quot;SvIOK_on&quot;.</p> <h3>Magic Variables</h3>
<p>[This section still under construction. Ignore everything here. Post no bills. Everything not permitted is forbidden.]</p>
<p>Any SV may be magical, that is, it has special features that a normal SV does not have. These features are stored in the SV structure in a linked list of &quot;struct magic&quot;'s, typedef'ed to &quot;MAGIC&quot;.</p>

<pre>    struct magic {
        MAGIC*      mg_moremagic;
        MGVTBL*     mg_virtual;
        U16         mg_private;
        char        mg_type;
        U8          mg_flags;
        I32         mg_len;
        SV*         mg_obj;
        char*       mg_ptr;
    };
</pre>
<p>Note this is current as of patchlevel 0, and could change at any time.</p> <h3>Assigning Magic</h3>
<p>Perl adds magic to an SV using the sv_magic function:</p>

<pre>  void sv_magic(SV* sv, SV* obj, int how, const char* name, I32 namlen);
</pre>
<p>The &quot;sv&quot; argument is a pointer to the SV that is to acquire a new magical feature.</p>
<p>If &quot;sv&quot; is not already magical, Perl uses the &quot;SvUPGRADE&quot; macro to convert &quot;sv&quot; to type &quot;SVt_PVMG&quot;. Perl then continues by adding new magic to the beginning of the linked list of magical features. Any prior entry of the same type of magic is deleted. Note that this can be overridden, and multiple instances of the same type of magic can be associated with an SV.</p>
<p>The &quot;name&quot; and &quot;namlen&quot; arguments are used to associate a string with the magic, typically the name of a variable. &quot;namlen&quot; is stored in the &quot;mg_len&quot; field and if &quot;name&quot; is non-null then either a &quot;savepvn&quot; copy of &quot;name&quot; or &quot;name&quot; itself is stored in the &quot;mg_ptr&quot; field, depending on whether &quot;namlen&quot; is greater than zero or equal to zero respectively. As a special case, if &quot;(name &amp;&amp; namlen == HEf_SVKEY)&quot; then &quot;name&quot; is assumed to contain an &quot;SV*&quot; and is stored as-is with its REFCNT incremented.</p>
<p>The sv_magic function uses &quot;how&quot; to determine which, if any, predefined &quot;Magic Virtual Table&quot; should be assigned to the &quot;mg_virtual&quot; field. See the &quot;Magic Virtual Tables&quot; section below. The &quot;how&quot; argument is also stored in the &quot;mg_type&quot; field. The value of &quot;how&quot; should be chosen from the set of macros &quot;PERL_MAGIC_foo&quot; found in <i>perl.h</i>. Note that before these macros were added, Perl internals used to directly use character literals, so you may occasionally come across old code or documentation referring to 'U' magic rather than &quot;PERL_MAGIC_uvar&quot; for example.</p>
<p>The &quot;obj&quot; argument is stored in the &quot;mg_obj&quot; field of the &quot;MAGIC&quot; structure. If it is not the same as the &quot;sv&quot; argument, the reference count of the &quot;obj&quot; object is incremented. If it is the same, or if the &quot;how&quot; argument is &quot;PERL_MAGIC_arylen&quot;, &quot;PERL_MAGIC_regdatum&quot;, &quot;PERL_MAGIC_regdata&quot;, or if it is a NULL pointer, then &quot;obj&quot; is merely stored, without the reference count being incremented.</p>
<p>See also &quot;sv_magicext&quot; in perlapi for a more flexible way to add magic to an SV.</p>
<p>There is also a function to add magic to an &quot;HV&quot;:</p>

<pre>    void hv_magic(HV *hv, GV *gv, int how);
</pre>
<p>This simply calls &quot;sv_magic&quot; and coerces the &quot;gv&quot; argument into an &quot;SV&quot;.</p>
<p>To remove the magic from an SV, call the function sv_unmagic:</p>

<pre>    int sv_unmagic(SV *sv, int type);
</pre>
<p>The &quot;type&quot; argument should be equal to the &quot;how&quot; value when the &quot;SV&quot; was initially made magical.</p>
<p>However, note that &quot;sv_unmagic&quot; removes all magic of a certain &quot;type&quot; from the &quot;SV&quot;. If you want to remove only certain magic of a &quot;type&quot; based on the magic virtual table, use &quot;sv_unmagicext&quot; instead:</p>

<pre>    int sv_unmagicext(SV *sv, int type, MGVTBL *vtbl);
</pre> <h3>Magic Virtual Tables</h3>
<p>The &quot;mg_virtual&quot; field in the &quot;MAGIC&quot; structure is a pointer to an &quot;MGVTBL&quot;, which is a structure of function pointers and stands for &quot;Magic Virtual Table&quot; to handle the various operations that might be applied to that variable.</p>
<p>The &quot;MGVTBL&quot; has five (or sometimes eight) pointers to the following routine types:</p>

<pre>    int  (*svt_get)  (pTHX_ SV* sv, MAGIC* mg);
    int  (*svt_set)  (pTHX_ SV* sv, MAGIC* mg);
    U32  (*svt_len)  (pTHX_ SV* sv, MAGIC* mg);
    int  (*svt_clear)(pTHX_ SV* sv, MAGIC* mg);
    int  (*svt_free) (pTHX_ SV* sv, MAGIC* mg);
    int  (*svt_copy) (pTHX_ SV *sv, MAGIC* mg, SV *nsv,
                                          const char *name, I32 namlen);
    int  (*svt_dup)  (pTHX_ MAGIC *mg, CLONE_PARAMS *param);
    int  (*svt_local)(pTHX_ SV *nsv, MAGIC *mg);
</pre>
<p>This MGVTBL structure is set at compile-time in <i>perl.h</i> and there are currently 32 types. These different structures contain pointers to various routines that perform additional actions depending on which function is being called.</p>

<pre>   Function pointer    Action taken
   ----------------    ------------
   svt_get             Do something before the value of the SV is
                       retrieved.
   svt_set             Do something after the SV is assigned a value.
   svt_len             Report on the SV's length.
   svt_clear           Clear something the SV represents.
   svt_free            Free any extra storage associated with the SV.
   svt_copy            copy tied variable magic to a tied element
   svt_dup             duplicate a magic structure during thread cloning
   svt_local           copy magic to local value during 'local'
</pre>
<p>For instance, the MGVTBL structure called &quot;vtbl_sv&quot; (which corresponds to an &quot;mg_type&quot; of &quot;PERL_MAGIC_sv&quot;) contains:</p>

<pre>    { magic_get, magic_set, magic_len, 0, 0 }
</pre>
<p>Thus, when an SV is determined to be magical and of type &quot;PERL_MAGIC_sv&quot;, if a get operation is being performed, the routine &quot;magic_get&quot; is called. All the various routines for the various magical types begin with &quot;magic_&quot;. NOTE: the magic routines are not considered part of the Perl API, and may not be exported by the Perl library.</p>
<p>The last three slots are a recent addition, and for source code compatibility they are only checked for if one of the three flags &quot;MGf_COPY&quot;, &quot;MGf_DUP&quot;, or &quot;MGf_LOCAL&quot; is set in mg_flags. This means that most code can continue declaring a vtable as a 5-element value. These three are currently used exclusively by the threading code, and are highly subject to change.</p>
<p>The current kinds of Magic Virtual Tables are:</p>

<pre> mg_type
 (old-style char and macro)   MGVTBL         Type of magic
 --------------------------   ------         -------------
 \0 PERL_MAGIC_sv             vtbl_sv        Special scalar variable
 #  PERL_MAGIC_arylen         vtbl_arylen    Array length ($#ary)
 %  PERL_MAGIC_rhash          (none)         Extra data for restricted
                                             hashes
 *  PERL_MAGIC_debugvar       vtbl_debugvar  $DB::single, signal, trace
                                             vars
 .  PERL_MAGIC_pos            vtbl_pos       pos() lvalue
 :  PERL_MAGIC_symtab         (none)         Extra data for symbol
                                             tables
 &lt;  PERL_MAGIC_backref        vtbl_backref   For weak ref data
 @  PERL_MAGIC_arylen_p       (none)         To move arylen out of XPVAV
 B  PERL_MAGIC_bm             vtbl_regexp    Boyer-Moore
                                             (fast string search)
 c  PERL_MAGIC_overload_table vtbl_ovrld     Holds overload table
                                             (AMT) on stash
 D  PERL_MAGIC_regdata        vtbl_regdata   Regex match position data
                                             (@+ and @- vars)
 d  PERL_MAGIC_regdatum       vtbl_regdatum  Regex match position data
                                             element
 E  PERL_MAGIC_env            vtbl_env       %ENV hash
 e  PERL_MAGIC_envelem        vtbl_envelem   %ENV hash element
 f  PERL_MAGIC_fm             vtbl_regexp    Formline
                                             ('compiled' format)
 g  PERL_MAGIC_regex_global   vtbl_mglob     m//g target
 H  PERL_MAGIC_hints          vtbl_hints     %^H hash
 h  PERL_MAGIC_hintselem      vtbl_hintselem %^H hash element
 I  PERL_MAGIC_isa            vtbl_isa       @ISA array
 i  PERL_MAGIC_isaelem        vtbl_isaelem   @ISA array element
 k  PERL_MAGIC_nkeys          vtbl_nkeys     scalar(keys()) lvalue
 L  PERL_MAGIC_dbfile         (none)         Debugger %_&lt;filename
 l  PERL_MAGIC_dbline         vtbl_dbline    Debugger %_&lt;filename
                                             element
 N  PERL_MAGIC_shared         (none)         Shared between threads
 n  PERL_MAGIC_shared_scalar  (none)         Shared between threads
 o  PERL_MAGIC_collxfrm       vtbl_collxfrm  Locale transformation
 P  PERL_MAGIC_tied           vtbl_pack      Tied array or hash
 p  PERL_MAGIC_tiedelem       vtbl_packelem  Tied array or hash element
 q  PERL_MAGIC_tiedscalar     vtbl_packelem  Tied scalar or handle
 r  PERL_MAGIC_qr             vtbl_regexp    Precompiled qr// regex
 S  PERL_MAGIC_sig            vtbl_sig       %SIG hash
 s  PERL_MAGIC_sigelem        vtbl_sigelem   %SIG hash element
 t  PERL_MAGIC_taint          vtbl_taint     Taintedness
 U  PERL_MAGIC_uvar           vtbl_uvar      Available for use by
                                             extensions
 u  PERL_MAGIC_uvar_elem      (none)         Reserved for use by
                                             extensions
 V  PERL_MAGIC_vstring        (none)         SV was vstring literal
 v  PERL_MAGIC_vec            vtbl_vec       vec() lvalue
 w  PERL_MAGIC_utf8           vtbl_utf8      Cached UTF-8 information
 X  PERL_MAGIC_destruct       vtbl_destruct  destruct callback
 x  PERL_MAGIC_substr         vtbl_substr    substr() lvalue
 Y  PERL_MAGIC_nonelem        vtbl_nonelem   Array element that does not
                                             exist
 y  PERL_MAGIC_defelem        vtbl_defelem   Shadow &quot;foreach&quot; iterator
                                             variable / smart parameter
                                             vivification
 Z  PERL_MAGIC_hook           vtbl_hook      %{^HOOK} hash
 z  PERL_MAGIC_hookelem       vtbl_hookelem  %{^HOOK} hash element
 \  PERL_MAGIC_lvref          vtbl_lvref     Lvalue reference
                                             constructor
 ]  PERL_MAGIC_checkcall      vtbl_checkcall Inlining/mutation of call
                                             to this CV
 ^  PERL_MAGIC_extvalue       (none)         Value magic available for
                                             use by extensions
 ~  PERL_MAGIC_ext            (none)         Variable magic available
                                             for use by extensions
</pre>
<p>When an uppercase and lowercase letter both exist in the table, then the uppercase letter is typically used to represent some kind of composite type (a list or a hash), and the lowercase letter is used to represent an element of that composite type. Some internals code makes use of this case relationship. However, 'v' and 'V' (vec and v-string) are in no way related.</p>
<p>The &quot;PERL_MAGIC_ext&quot;, &quot;PERL_MAGIC_extvalue&quot; and &quot;PERL_MAGIC_uvar&quot; magic types are defined specifically for use by extensions and will not be used by perl itself. Extensions can use &quot;PERL_MAGIC_ext&quot; or &quot;PERL_MAGIC_extvalue&quot; magic to 'attach' private information to variables (typically objects). This is especially useful because there is no way for normal perl code to corrupt this private information (unlike using extra elements of a hash object). &quot;PERL_MAGIC_extvalue&quot; is value magic (unlike &quot;PERL_MAGIC_ext&quot; and &quot;PERL_MAGIC_uvar&quot;) meaning that on localization the new value will not be magical.</p>
<p>Similarly, &quot;PERL_MAGIC_uvar&quot; magic can be used much like <b>tie()</b> to call a C function any time a scalar's value is used or changed. The &quot;MAGIC&quot;'s &quot;mg_ptr&quot; field points to a &quot;ufuncs&quot; structure:</p>

<pre>    struct ufuncs {
        I32 (*uf_val)(pTHX_ IV, SV*);
        I32 (*uf_set)(pTHX_ IV, SV*);
        IV uf_index;
    };
</pre>
<p>When the SV is read from or written to, the &quot;uf_val&quot; or &quot;uf_set&quot; function will be called with &quot;uf_index&quot; as the first arg and a pointer to the SV as the second. A simple example of how to add &quot;PERL_MAGIC_uvar&quot; magic is shown below. Note that the ufuncs structure is copied by sv_magic, so you can safely allocate it on the stack.</p>

<pre>    void
    Umagic(sv)
        SV *sv;
    PREINIT:
        struct ufuncs uf;
    CODE:
        uf.uf_val   = &amp;my_get_fn;
        uf.uf_set   = &amp;my_set_fn;
        uf.uf_index = 0;
        sv_magic(sv, 0, PERL_MAGIC_uvar, (char*)&amp;uf, sizeof(uf));
</pre>
<p>Attaching &quot;PERL_MAGIC_uvar&quot; to arrays is permissible but has no effect.</p>
<p>For hashes there is a specialized hook that gives control over hash keys (but not values). This hook calls &quot;PERL_MAGIC_uvar&quot; 'get' magic if the &quot;set&quot; function in the &quot;ufuncs&quot; structure is NULL. The hook is activated whenever the hash is accessed with a key specified as an &quot;SV&quot; through the functions &quot;hv_store_ent&quot;, &quot;hv_fetch_ent&quot;, &quot;hv_delete_ent&quot;, and &quot;hv_exists_ent&quot;. Accessing the key as a string through the functions without the &quot;..._ent&quot; suffix circumvents the hook. See &quot;GUTS&quot; in Hash::Util::FieldHash for a detailed description.</p>
<p>Note that because multiple extensions may be using &quot;PERL_MAGIC_ext&quot; or &quot;PERL_MAGIC_uvar&quot; magic, it is important for extensions to take extra care to avoid conflict. Typically only using the magic on objects blessed into the same class as the extension is sufficient. For &quot;PERL_MAGIC_ext&quot; magic, it is usually a good idea to define an &quot;MGVTBL&quot;, even if all its fields will be 0, so that individual &quot;MAGIC&quot; pointers can be identified as a particular kind of magic using their magic virtual table. &quot;mg_findext&quot; provides an easy way to do that:</p>

<pre>    STATIC MGVTBL my_vtbl = { 0, 0, 0, 0, 0, 0, 0, 0 };
    MAGIC *mg;
    if ((mg = mg_findext(sv, PERL_MAGIC_ext, &amp;my_vtbl))) {
        /* this is really ours, not another module's PERL_MAGIC_ext */
        my_priv_data_t *priv = (my_priv_data_t *)mg-&gt;mg_ptr;
        ...
    }
</pre>
<p>Also note that the &quot;sv_set*()&quot; and &quot;sv_cat*()&quot; functions described earlier do <b>not</b> invoke 'set' magic on their targets. This must be done by the user either by calling the SvSETMAGIC() macro after calling these functions, or by using one of the &quot;sv_set*_mg()&quot; or &quot;sv_cat*_mg()&quot; functions. Similarly, generic C code must call the SvGETMAGIC() macro to invoke any 'get' magic if they use an SV obtained from external sources in functions that don't handle magic. See perlapi for a description of these functions. For example, calls to the &quot;sv_cat*()&quot; functions typically need to be followed by SvSETMAGIC(), but they don't need a prior SvGETMAGIC() since their implementation handles 'get' magic.</p> <h3>Finding Magic</h3>
<pre>    MAGIC *mg_find(SV *sv, int type); /* Finds the magic pointer of that
                                       * type */
</pre>
<p>This routine returns a pointer to a &quot;MAGIC&quot; structure stored in the SV. If the SV does not have that magical feature, &quot;NULL&quot; is returned. If the SV has multiple instances of that magical feature, the first one will be returned. &quot;mg_findext&quot; can be used to find a &quot;MAGIC&quot; structure of an SV based on both its magic type and its magic virtual table:</p>

<pre>    MAGIC *mg_findext(SV *sv, int type, MGVTBL *vtbl);
</pre>
<p>Also, if the SV passed to &quot;mg_find&quot; or &quot;mg_findext&quot; is not of type SVt_PVMG, Perl may core dump.</p>

<pre>    int mg_copy(SV* sv, SV* nsv, const char* key, STRLEN klen);
</pre>
<p>This routine checks to see what types of magic &quot;sv&quot; has. If the mg_type field is an uppercase letter, then the mg_obj is copied to &quot;nsv&quot;, but the mg_type field is changed to be the lowercase letter.</p> <h3>Understanding the Magic of Tied Hashes and Arrays</h3>
<p>Tied hashes and arrays are magical beasts of the &quot;PERL_MAGIC_tied&quot; magic type.</p>
<p>WARNING: As of the 5.004 release, proper usage of the array and hash access functions requires understanding a few caveats. Some of these caveats are actually considered bugs in the API, to be fixed in later releases, and are bracketed with [MAYCHANGE] below. If you find yourself actually applying such information in this section, be aware that the behavior may change in the future, umm, without warning.</p>
<p>The perl tie function associates a variable with an object that implements the various GET, SET, etc methods. To perform the equivalent of the perl tie function from an XSUB, you must mimic this behaviour. The code below carries out the necessary steps -- firstly it creates a new hash, and then creates a second hash which it blesses into the class which will implement the tie methods. Lastly it ties the two hashes together, and returns a reference to the new tied hash. Note that the code below does NOT call the TIEHASH method in the MyTie class - see &quot;Calling Perl Routines from within C Programs&quot; for details on how to do this.</p>

<pre>    SV*
    mytie()
    PREINIT:
        HV *hash;
        HV *stash;
        SV *tie;
    CODE:
        hash = newHV();
        tie = newRV_noinc((SV*)newHV());
        stash = gv_stashpv(&quot;MyTie&quot;, GV_ADD);
        sv_bless(tie, stash);
        hv_magic(hash, (GV*)tie, PERL_MAGIC_tied);
        SvREFCNT_dec(tie); /* hv_magic() increases tie ref count */
        RETVAL = newRV_noinc(hash);
    OUTPUT:
        RETVAL
</pre>
<p>The &quot;av_store&quot; function, when given a tied array argument, merely copies the magic of the array onto the value to be &quot;stored&quot;, using &quot;mg_copy&quot;. It may also return NULL, indicating that the value did not actually need to be stored in the array. [MAYCHANGE] After a call to &quot;av_store&quot; on a tied array, the caller will usually need to call mg_set(val) to actually invoke the perl level &quot;STORE&quot; method on the TIEARRAY object. If &quot;av_store&quot; did return NULL, a call to SvREFCNT_dec(val) will also be usually necessary to avoid a memory leak. [/MAYCHANGE]</p>
<p>The previous paragraph is applicable verbatim to tied hash access using the &quot;hv_store&quot; and &quot;hv_store_ent&quot; functions as well.</p>
<p>&quot;av_fetch&quot; and the corresponding hash functions &quot;hv_fetch&quot; and &quot;hv_fetch_ent&quot; actually return an undefined mortal value whose magic has been initialized using &quot;mg_copy&quot;. Note the value so returned does not need to be deallocated, as it is already mortal. [MAYCHANGE] But you will need to call mg_get() on the returned value in order to actually invoke the perl level &quot;FETCH&quot; method on the underlying TIE object. Similarly, you may also call mg_set() on the return value after possibly assigning a suitable value to it using &quot;sv_setsv&quot;, which will invoke the &quot;STORE&quot; method on the TIE object. [/MAYCHANGE]</p>
<p>[MAYCHANGE] In other words, the array or hash fetch/store functions don't really fetch and store actual values in the case of tied arrays and hashes. They merely call &quot;mg_copy&quot; to attach magic to the values that were meant to be &quot;stored&quot; or &quot;fetched&quot;. Later calls to &quot;mg_get&quot; and &quot;mg_set&quot; actually do the job of invoking the TIE methods on the underlying objects. Thus the magic mechanism currently implements a kind of lazy access to arrays and hashes.</p>
<p>Currently (as of perl version 5.004), use of the hash and array access functions requires the user to be aware of whether they are operating on &quot;normal&quot; hashes and arrays, or on their tied variants. The API may be changed to provide more transparent access to both tied and normal data types in future versions. [/MAYCHANGE]</p>
<p>You would do well to understand that the TIEARRAY and TIEHASH interfaces are mere sugar to invoke some perl method calls while using the uniform hash and array syntax. The use of this sugar imposes some overhead (typically about two to four extra opcodes per FETCH/STORE operation, in addition to the creation of all the mortal variables required to invoke the methods). This overhead will be comparatively small if the TIE methods are themselves substantial, but if they are only a few statements long, the overhead will not be insignificant.</p> <h3>Localizing changes</h3>
<p>Perl has a very handy construction</p>

<pre>  {
    local $var = 2;
    ...
  }
</pre>
<p>This construction is <i>approximately</i> equivalent to</p>

<pre>  {
    my $oldvar = $var;
    $var = 2;
    ...
    $var = $oldvar;
  }
</pre>
<p>The biggest difference is that the first construction would reinstate the initial value of $var, irrespective of how control exits the block: &quot;goto&quot;, &quot;return&quot;, &quot;die&quot;/&quot;eval&quot;, etc. It is a little bit more efficient as well.</p>
<p>There is a way to achieve a similar task from C via Perl API: create a <i>pseudo-block</i>, and arrange for some changes to be automatically undone at the end of it, either explicit, or via a non-local exit (via <b>die()</b>). A <i>block</i>-like construct is created by a pair of &quot;ENTER&quot;/&quot;LEAVE&quot; macros (see &quot;Returning a Scalar&quot; in perlcall). Such a construct may be created specially for some important localized task, or an existing one (like boundaries of enclosing Perl subroutine/block, or an existing pair for freeing TMPs) may be used. (In the second case the overhead of additional localization must be almost negligible.) Note that any XSUB is automatically enclosed in an &quot;ENTER&quot;/&quot;LEAVE&quot; pair.</p>
<p>Inside such a <i>pseudo-block</i> the following service is available:</p>
<dl> 
<dt>&quot;SAVEINT(int i)&quot;</dt> 
 
<dt>&quot;SAVEIV(IV i)&quot;</dt> 
 
<dt>&quot;SAVEI32(I32 i)&quot;</dt> 
 
<dt>&quot;SAVEI8(I8 i)&quot;</dt> 
 
<dt>&quot;SAVEI16(I16 i)&quot;</dt> 
 
<dt>&quot;SAVEBOOL(int i)&quot;</dt> 
 
<dt>&quot;SAVESTRLEN(STRLEN i)&quot;</dt> 
<dd>These macros arrange things to restore the value of integer variable &quot;i&quot; at the end of the enclosing <i>pseudo-block</i>.</dd> 
<dt>SAVESPTR(s)</dt> 
 
<dt>SAVEPPTR(p)</dt> 
<dd>These macros arrange things to restore the value of pointers &quot;s&quot; and &quot;p&quot;. &quot;s&quot; must be a pointer of a type which survives conversion to &quot;SV*&quot; and back, &quot;p&quot; should be able to survive conversion to &quot;char*&quot; and back.</dd> 
<dt>&quot;SAVERCPV(char **ppv)&quot;</dt> 
<dd>This macro arranges to restore the value of a &quot;char *&quot; variable which was allocated with a call to rcpv_new() to its previous state when the current pseudo block is completed. The pointer stored in *ppv at the time of the call will be refcount incremented and stored on the save stack. Later when the current <i>pseudo-block</i> is completed the value stored in *ppv will be refcount decremented, and the previous value restored from the savestack which will also be refcount decremented. <p>This is the &quot;RCPV&quot; equivalent of SAVEGENERICSV().</p> </dd> 
<dt>&quot;SAVEGENERICSV(SV **psv)&quot;</dt> 
<dd>This macro arranges to restore the value of a &quot;SV *&quot; variable to its previous state when the current pseudo block is completed. The pointer stored in *psv at the time of the call will be refcount incremented and stored on the save stack. Later when the current <i>pseudo-block</i> is completed the value stored in *ppv will be refcount decremented, and the previous value restored from the savestack which will also be refcount decremented. This the C equivalent of &quot;local $sv&quot;.</dd> 
<dt>&quot;SAVEFREESV(SV *sv)&quot;</dt> 
<dd>The refcount of &quot;sv&quot; will be decremented at the end of <i>pseudo-block</i>. This is similar to &quot;sv_2mortal&quot; in that it is also a mechanism for doing a delayed &quot;SvREFCNT_dec&quot;. However, while &quot;sv_2mortal&quot; extends the lifetime of &quot;sv&quot; until the beginning of the next statement, &quot;SAVEFREESV&quot; extends it until the end of the enclosing scope. These lifetimes can be wildly different. <p>Also compare &quot;SAVEMORTALIZESV&quot;.</p> </dd> 
<dt>&quot;SAVEMORTALIZESV(SV *sv)&quot;</dt> 
<dd>Just like &quot;SAVEFREESV&quot;, but mortalizes &quot;sv&quot; at the end of the current scope instead of decrementing its reference count. This usually has the effect of keeping &quot;sv&quot; alive until the statement that called the currently live scope has finished executing.</dd> 
<dt>&quot;SAVEFREEOP(OP *op)&quot;</dt> 
<dd>The &quot;OP *&quot; is op_free()ed at the end of <i>pseudo-block</i>.</dd> 
<dt>SAVEFREEPV(p)</dt> 
<dd>The chunk of memory which is pointed to by &quot;p&quot; is Safefree()ed at the end of the current <i>pseudo-block</i>.</dd> 
<dt>&quot;SAVEFREERCPV(char *pv)&quot;</dt> 
<dd>Ensures that a &quot;char *&quot; which was created by a call to rcpv_new() is rcpv_free()ed at the end of the current <i>pseudo-block</i>. <p>This is the RCPV equivalent of SAVEFREESV().</p> </dd> 
<dt>&quot;SAVECLEARSV(SV *sv)&quot;</dt> 
<dd>Clears a slot in the current scratchpad which corresponds to &quot;sv&quot; at the end of <i>pseudo-block</i>.</dd> 
<dt>&quot;SAVEDELETE(HV *hv, char *key, I32 length)&quot;</dt> 
<dd>The key &quot;key&quot; of &quot;hv&quot; is deleted at the end of <i>pseudo-block</i>. The string pointed to by &quot;key&quot; is <b>Safefree()</b>ed. If one has a <i>key</i> in short-lived storage, the corresponding string may be reallocated like this:  <pre>  SAVEDELETE(PL_defstash, savepv(tmpbuf), strlen(tmpbuf));
    </pre> </dd> 
<dt>&quot;SAVEDESTRUCTOR(DESTRUCTORFUNC_NOCONTEXT_t f, void *p)&quot;</dt> 
<dd>At the end of <i>pseudo-block</i> the function &quot;f&quot; is called with the only argument &quot;p&quot; which may be NULL.</dd> 
<dt>&quot;SAVEDESTRUCTOR_X(DESTRUCTORFUNC_t f, void *p)&quot;</dt> 
<dd>At the end of <i>pseudo-block</i> the function &quot;f&quot; is called with the implicit context argument (if any), and &quot;p&quot; which may be NULL. <p>Note the <i>end of the current pseudo-block</i> may occur much later than the <i>end of the current statement</i>. You may wish to look at the MORTALSVFUNC_X() macro instead.</p> </dd> 
<dt>&quot;MORTALSVFUNC_X(SVFUNC_t f, SV *sv)&quot;</dt> 
<dd>At the end of <i>the current statement</i> the function &quot;f&quot; is called with the implicit context argument (if any), and &quot;sv&quot; which may be NULL. <p>Be aware that the parameter argument to the destructor function differs from the related SAVEDESTRUCTOR_X() in that it MUST be either NULL or an &quot;SV*&quot;.</p> <p>Note the <i>end of the current statement</i> may occur much before the <i>end of the current pseudo-block</i>. You may wish to look at the SAVEDESTRUCTOR_X() macro instead.</p> </dd> 
<dt>&quot;MORTALDESTRUCTOR_SV(SV *coderef, SV *args)&quot;</dt> 
<dd>At the end of <i>the current statement</i> the Perl function contained in &quot;coderef&quot; is called with the arguments provided (if any) in &quot;args&quot;. See the documentation for mortal_destructor_sv() for details on the &quot;args&quot; parameter is handled. <p>Note the <i>end of the current statement</i> may occur much before the <i>end of the current pseudo-block</i>. If you wish to call a perl function at the end of the current pseudo block you should use the SAVEDESTRUCTOR_X() API instead, which will require you create a C wrapper to call the Perl function.</p> </dd> 
<dt>SAVESTACK_POS()</dt> 
<dd>The current offset on the Perl internal stack (cf. &quot;SP&quot;) is restored at the end of <i>pseudo-block</i>.</dd>
</dl>
<p>The following API list contains functions, thus one needs to provide pointers to the modifiable data explicitly (either C pointers, or Perlish &quot;GV *&quot;s). Where the above macros take &quot;int&quot;, a similar function takes &quot;int *&quot;.</p>
<p>Other macros above have functions implementing them, but it's probably best to just use the macro, and not those or the ones below.</p>
<dl> 
<dt>&quot;SV* save_scalar(GV *gv)&quot;</dt> 
<dd>Equivalent to Perl code &quot;local $gv&quot;.</dd> 
<dt>&quot;AV* save_ary(GV *gv)&quot;</dt> 
 
<dt>&quot;HV* save_hash(GV *gv)&quot;</dt> 
<dd>Similar to &quot;save_scalar&quot;, but localize @gv and %gv.</dd> 
<dt>&quot;void save_item(SV *item)&quot;</dt> 
<dd>Duplicates the current value of &quot;SV&quot;. On the exit from the current &quot;ENTER&quot;/&quot;LEAVE&quot; <i>pseudo-block</i> the value of &quot;SV&quot; will be restored using the stored value. It doesn't handle magic. Use &quot;save_scalar&quot; if magic is affected.</dd> 
<dt>&quot;SV* save_svref(SV **sptr)&quot;</dt> 
<dd>Similar to &quot;save_scalar&quot;, but will reinstate an &quot;SV *&quot;.</dd> 
<dt>&quot;void save_aptr(AV **aptr)&quot;</dt> 
 
<dt>&quot;void save_hptr(HV **hptr)&quot;</dt> 
<dd>Similar to &quot;save_svref&quot;, but localize &quot;AV *&quot; and &quot;HV *&quot;.</dd>
</dl>
<p>The &quot;Alias&quot; module implements localization of the basic types within the <i>caller's scope</i>. People who are interested in how to localize things in the containing scope should take a look there too.</p> <h2>Subroutines</h2> <h3>XSUBs and the Argument Stack</h3>
<p>The XSUB mechanism is a simple way for Perl programs to access C subroutines. An XSUB routine will have a stack that contains the arguments from the Perl program, and a way to map from the Perl data structures to a C equivalent.</p>
<p>The stack arguments are accessible through the ST(n) macro, which returns the &quot;n&quot;'th stack argument. Argument 0 is the first argument passed in the Perl subroutine call. These arguments are &quot;SV*&quot;, and can be used anywhere an &quot;SV*&quot; is used.</p>
<p>Most of the time, output from the C routine can be handled through use of the RETVAL and OUTPUT directives. However, there are some cases where the argument stack is not already long enough to handle all the return values. An example is the POSIX <b>tzname()</b> call, which takes no arguments, but returns two, the local time zone's standard and summer time abbreviations.</p>
<p>To handle this situation, the PPCODE directive is used and the stack is extended using the macro:</p>

<pre>    EXTEND(SP, num);
</pre>
<p>where &quot;SP&quot; is the macro that represents the local copy of the stack pointer, and &quot;num&quot; is the number of elements the stack should be extended by.</p>
<p>Now that there is room on the stack, values can be pushed on it using &quot;PUSHs&quot; macro. The pushed values will often need to be &quot;mortal&quot; (See &quot;Reference Counts and Mortality&quot;):</p>

<pre>    PUSHs(sv_2mortal(newSViv(an_integer)))
    PUSHs(sv_2mortal(newSVuv(an_unsigned_integer)))
    PUSHs(sv_2mortal(newSVnv(a_double)))
    PUSHs(sv_2mortal(newSVpv(&quot;Some String&quot;,0)))
    /* Although the last example is better written as the more
     * efficient: */
    PUSHs(newSVpvs_flags(&quot;Some String&quot;, SVs_TEMP))
</pre>
<p>And now the Perl program calling &quot;tzname&quot;, the two values will be assigned as in:</p>

<pre>    ($standard_abbrev, $summer_abbrev) = POSIX::tzname;
</pre>
<p>An alternate (and possibly simpler) method to pushing values on the stack is to use the macro:</p>

<pre>    XPUSHs(SV*)
</pre>
<p>This macro automatically adjusts the stack for you, if needed. Thus, you do not need to call &quot;EXTEND&quot; to extend the stack.</p>
<p>Despite their suggestions in earlier versions of this document the macros &quot;(X)PUSH[iunp]&quot; are <i>not</i> suited to XSUBs which return multiple results. For that, either stick to the &quot;(X)PUSHs&quot; macros shown above, or use the new &quot;m(X)PUSH[iunp]&quot; macros instead; see &quot;Putting a C value on Perl stack&quot;.</p>
<p>For more information, consult perlxs and perlxstut.</p> <h3>Autoloading with XSUBs</h3>
<p>If an AUTOLOAD routine is an XSUB, as with Perl subroutines, Perl puts the fully-qualified name of the autoloaded subroutine in the $AUTOLOAD variable of the XSUB's package.</p>
<p>But it also puts the same information in certain fields of the XSUB itself:</p>

<pre>    HV *stash           = CvSTASH(cv);
    const char *subname = SvPVX(cv);
    STRLEN name_length  = SvCUR(cv); /* in bytes */
    U32 is_utf8         = SvUTF8(cv);
</pre>
<p>SvPVX(cv) contains just the sub name itself, not including the package. For an AUTOLOAD routine in UNIVERSAL or one of its superclasses, CvSTASH(cv) returns NULL during a method call on a nonexistent package.</p>
<p><b>Note</b>: Setting $AUTOLOAD stopped working in 5.6.1, which did not support XS AUTOLOAD subs at all. Perl 5.8.0 introduced the use of fields in the XSUB itself. Perl 5.16.0 restored the setting of $AUTOLOAD. If you need to support 5.8-5.14, use the XSUB's fields.</p> <h3>Calling Perl Routines from within C Programs</h3>
<p>There are four routines that can be used to call a Perl subroutine from within a C program. These four are:</p>

<pre>    I32  call_sv(SV*, I32);
    I32  call_pv(const char*, I32);
    I32  call_method(const char*, I32);
    I32  call_argv(const char*, I32, char**);
</pre>
<p>The routine most often used is &quot;call_sv&quot;. The &quot;SV*&quot; argument contains either the name of the Perl subroutine to be called, or a reference to the subroutine. The second argument consists of flags that control the context in which the subroutine is called, whether or not the subroutine is being passed arguments, how errors should be trapped, and how to treat return values.</p>
<p>All four routines return the number of arguments that the subroutine returned on the Perl stack.</p>
<p>These routines used to be called &quot;perl_call_sv&quot;, etc., before Perl v5.6.0, but those names are now deprecated; macros of the same name are provided for compatibility.</p>
<p>When using any of these routines (except &quot;call_argv&quot;), the programmer must manipulate the Perl stack. These include the following macros and functions:</p>

<pre>    dSP
    SP
    PUSHMARK()
    PUTBACK
    SPAGAIN
    ENTER
    SAVETMPS
    FREETMPS
    LEAVE
    XPUSH*()
    POP*()
</pre>
<p>For a detailed description of calling conventions from C to Perl, consult perlcall.</p> <h3>Putting a C value on Perl stack</h3>
<p>A lot of opcodes (this is an elementary operation in the internal perl stack machine) put an SV* on the stack. However, as an optimization the corresponding SV is (usually) not recreated each time. The opcodes reuse specially assigned SVs (<i>target</i>s) which are (as a corollary) not constantly freed/created.</p>
<p>Each of the targets is created only once (but see &quot;Scratchpads and recursion&quot; below), and when an opcode needs to put an integer, a double, or a string on the stack, it just sets the corresponding parts of its <i>target</i> and puts the <i>target</i> on stack.</p>
<p>The macro to put this target on stack is &quot;PUSHTARG&quot;, and it is directly used in some opcodes, as well as indirectly in zillions of others, which use it via &quot;(X)PUSH[iunp]&quot;.</p>
<p>Because the target is reused, you must be careful when pushing multiple values on the stack. The following code will not do what you think:</p>

<pre>    XPUSHi(10);
    XPUSHi(20);
</pre>
<p>This translates as &quot;set &quot;TARG&quot; to 10, push a pointer to &quot;TARG&quot; onto the stack; set &quot;TARG&quot; to 20, push a pointer to &quot;TARG&quot; onto the stack&quot;. At the end of the operation, the stack does not contain the values 10 and 20, but actually contains two pointers to &quot;TARG&quot;, which we have set to 20.</p>
<p>If you need to push multiple different values then you should either use the &quot;(X)PUSHs&quot; macros, or else use the new &quot;m(X)PUSH[iunp]&quot; macros, none of which make use of &quot;TARG&quot;. The &quot;(X)PUSHs&quot; macros simply push an SV* on the stack, which, as noted under &quot;XSUBs and the Argument Stack&quot;, will often need to be &quot;mortal&quot;. The new &quot;m(X)PUSH[iunp]&quot; macros make this a little easier to achieve by creating a new mortal for you (via &quot;(X)PUSHmortal&quot;), pushing that onto the stack (extending it if necessary in the case of the &quot;mXPUSH[iunp]&quot; macros), and then setting its value. Thus, instead of writing this to &quot;fix&quot; the example above:</p>

<pre>    XPUSHs(sv_2mortal(newSViv(10)))
    XPUSHs(sv_2mortal(newSViv(20)))
</pre>
<p>you can simply write:</p>

<pre>    mXPUSHi(10)
    mXPUSHi(20)
</pre>
<p>On a related note, if you do use &quot;(X)PUSH[iunp]&quot;, then you're going to need a &quot;dTARG&quot; in your variable declarations so that the &quot;*PUSH*&quot; macros can make use of the local variable &quot;TARG&quot;. See also &quot;dTARGET&quot; and &quot;dXSTARG&quot;.</p>
<p>Be careful with TARG: each non-recursive call to your OP, or XSUB for dXSTARG, will use the same SV for TARG for each call, so you can't assume the SV is pristine since the results from the previous call to your OP or XSUB may still be in TARG.</p>
<p>Other state such as a cached numeric version of a PV or the cached UTF-8 length may also be set. You can avoid problems with this by using the normal sv_set*() APIs instead of trying to optimize by directly manipulating the SV.</p>
<p>For OPs that implement the &quot;OA_TARGLEX&quot; optimization, TARG may be special in other ways, there may be references to it, it might be blessed, it might be tied, or magical in other ways.</p>
<p>You must not use TARG to return a reference, since that reference will be live until the next time the OP or XSUB executes non-recursively, or until perl exits.</p> <h3>Scratchpads</h3>
<p>The question remains on when the SVs which are <i>target</i>s for opcodes are created. The answer is that they are created when the current unit--a subroutine or a file (for opcodes for statements outside of subroutines)--is compiled. During this time a special anonymous Perl array is created, which is called a scratchpad for the current unit.</p>
<p>A scratchpad keeps SVs which are lexicals for the current unit and are targets for opcodes. A previous version of this document stated that one can deduce that an SV lives on a scratchpad by looking on its flags: lexicals have &quot;SVs_PADMY&quot; set, and <i>target</i>s have &quot;SVs_PADTMP&quot; set. But this has never been fully true. &quot;SVs_PADMY&quot; could be set on a variable that no longer resides in any pad. While <i>target</i>s do have &quot;SVs_PADTMP&quot; set, it can also be set on variables that have never resided in a pad, but nonetheless act like <i>target</i>s. As of perl 5.21.5, the &quot;SVs_PADMY&quot; flag is no longer used and is defined as 0. SvPADMY() now returns true for anything without &quot;SVs_PADTMP&quot;.</p>
<p>The correspondence between OPs and <i>target</i>s is not 1-to-1. Different OPs in the compile tree of the unit can use the same target, if this would not conflict with the expected life of the temporary.</p> <h3>Scratchpads and recursion</h3>
<p>In fact it is not 100% true that a compiled unit contains a pointer to the scratchpad AV. In fact it contains a pointer to an AV of (initially) one element, and this element is the scratchpad AV. Why do we need an extra level of indirection?</p>
<p>The answer is <b>recursion</b>, and maybe <b>threads</b>. Both these can create several execution pointers going into the same subroutine. For the subroutine-child not write over the temporaries for the subroutine-parent (lifespan of which covers the call to the child), the parent and the child should have different scratchpads. (<i>And</i> the lexicals should be separate anyway!)</p>
<p>So each subroutine is born with an array of scratchpads (of length 1). On each entry to the subroutine it is checked that the current depth of the recursion is not more than the length of this array, and if it is, new scratchpad is created and pushed into the array.</p>
<p>The <i>target</i>s on this scratchpad are &quot;undef&quot;s, but they are already marked with correct flags.</p> <h2>Memory Allocation</h2> <h3>Allocation</h3>
<p>All memory meant to be used with the Perl API functions should be manipulated using the macros described in this section. The macros provide the necessary transparency between differences in the actual malloc implementation that is used within perl. Never pass pointers between &quot;Newx&quot;, &quot;Renew&quot;, &quot;Safefree&quot; and <i>libc</i> equivalents &quot;malloc&quot;, &quot;realloc&quot;, &quot;free&quot;. They are not from the same memory pool or allocator. Either an instant or delayed <i>SEGV</i> will occur, or subtle memory leaks or subtle heap corruption.</p>
<p>The following three macros are used to initially allocate memory :</p>

<pre>    Newx(pointer, number, type);
    Newxc(pointer, number, type, cast);
    Newxz(pointer, number, type);
</pre>
<p>The first argument &quot;pointer&quot; should be the name of a variable that will point to the newly allocated memory.</p>
<p>The second and third arguments &quot;number&quot; and &quot;type&quot; specify how many of the specified type of data structure should be allocated. The argument &quot;type&quot; is passed to &quot;sizeof&quot;. The final argument to &quot;Newxc&quot;, &quot;cast&quot;, should be used if the &quot;pointer&quot; argument is different from the &quot;type&quot; argument.</p>
<p>Unlike the &quot;Newx&quot; and &quot;Newxc&quot; macros, the &quot;Newxz&quot; macro calls &quot;memzero&quot; to zero out all the newly allocated memory.</p> <h3>Reallocation</h3>
<pre>    Renew(pointer, number, type);
    Renewc(pointer, number, type, cast);
    Safefree(pointer)
</pre>
<p>These three macros are used to change a memory buffer size or to free a piece of memory no longer needed. The arguments to &quot;Renew&quot; and &quot;Renewc&quot; match those of &quot;New&quot; and &quot;Newc&quot; with the exception of not needing the &quot;magic cookie&quot; argument.</p> <h3>Moving</h3>
<pre>    Move(source, dest, number, type);
    Copy(source, dest, number, type);
    Zero(dest, number, type);
</pre>
<p>These three macros are used to move, copy, or zero out previously allocated memory. The &quot;source&quot; and &quot;dest&quot; arguments point to the source and destination starting points. Perl will move, copy, or zero out &quot;number&quot; instances of the size of the &quot;type&quot; data structure (using the &quot;sizeof&quot; function).</p> <h2>PerlIO</h2>
<p>The most recent development releases of Perl have been experimenting with removing Perl's dependency on the &quot;normal&quot; standard I/O suite and allowing other stdio implementations to be used. This involves creating a new abstraction layer that then calls whichever implementation of stdio Perl was compiled with. All XSUBs should now use the functions in the PerlIO abstraction layer and not make any assumptions about what kind of stdio is being used.</p>
<p>For a complete description of the PerlIO abstraction, consult perlapio.</p> <h2>Compiled code</h2> <h3>Code tree</h3>
<p>Here we describe the internal form your code is converted to by Perl. Start with a simple example:</p>

<pre>  $a = $b + $c;
</pre>
<p>This is converted to a tree similar to this one:</p>

<pre>             assign-to
           /           \
          +             $a
        /   \
      $b     $c
</pre>
<p>(but slightly more complicated). This tree reflects the way Perl parsed your code, but has nothing to do with the execution order. There is an additional &quot;thread&quot; going through the nodes of the tree which shows the order of execution of the nodes. In our simplified example above it looks like:</p>

<pre>     $b ---&gt; $c ---&gt; + ---&gt; $a ---&gt; assign-to
</pre>
<p>But with the actual compile tree for &quot;$a = $b + $c&quot; it is different: some nodes <i>optimized away</i>. As a corollary, though the actual tree contains more nodes than our simplified example, the execution order is the same as in our example.</p> <h3>Examining the tree</h3>
<p>If you have your perl compiled for debugging (usually done with &quot;-DDEBUGGING&quot; on the &quot;Configure&quot; command line), you may examine the compiled tree by specifying &quot;-Dx&quot; on the Perl command line. The output takes several lines per node, and for &quot;$b+$c&quot; it looks like this:</p>

<pre>    5           TYPE = add  ===&gt; 6
                TARG = 1
                FLAGS = (SCALAR,KIDS)
                {
                    TYPE = null  ===&gt; (4)
                      (was rv2sv)
                    FLAGS = (SCALAR,KIDS)
                    {
    3                   TYPE = gvsv  ===&gt; 4
                        FLAGS = (SCALAR)
                        GV = main::b
                    }
                }
                {
                    TYPE = null  ===&gt; (5)
                      (was rv2sv)
                    FLAGS = (SCALAR,KIDS)
                    {
    4                   TYPE = gvsv  ===&gt; 5
                        FLAGS = (SCALAR)
                        GV = main::c
                    }
                }
</pre>
<p>This tree has 5 nodes (one per &quot;TYPE&quot; specifier), only 3 of them are not optimized away (one per number in the left column). The immediate children of the given node correspond to &quot;{}&quot; pairs on the same level of indentation, thus this listing corresponds to the tree:</p>

<pre>                   add
                 /     \
               null    null
                |       |
               gvsv    gvsv
</pre>
<p>The execution order is indicated by &quot;===&gt;&quot; marks, thus it is &quot;3 4 5 6&quot; (node 6 is not included into above listing), i.e., &quot;gvsv gvsv add whatever&quot;.</p>
<p>Each of these nodes represents an op, a fundamental operation inside the Perl core. The code which implements each operation can be found in the <i>pp*.c</i> files; the function which implements the op with type &quot;gvsv&quot; is &quot;pp_gvsv&quot;, and so on. As the tree above shows, different ops have different numbers of children: &quot;add&quot; is a binary operator, as one would expect, and so has two children. To accommodate the various different numbers of children, there are various types of op data structure, and they link together in different ways.</p>
<p>The simplest type of op structure is &quot;OP&quot;: this has no children. Unary operators, &quot;UNOP&quot;s, have one child, and this is pointed to by the &quot;op_first&quot; field. Binary operators (&quot;BINOP&quot;s) have not only an &quot;op_first&quot; field but also an &quot;op_last&quot; field. The most complex type of op is a &quot;LISTOP&quot;, which has any number of children. In this case, the first child is pointed to by &quot;op_first&quot; and the last child by &quot;op_last&quot;. The children in between can be found by iteratively following the &quot;OpSIBLING&quot; pointer from the first child to the last (but see below).</p>
<p>There are also some other op types: a &quot;PMOP&quot; holds a regular expression, and has no children, and a &quot;LOOP&quot; may or may not have children. If the &quot;op_children&quot; field is non-zero, it behaves like a &quot;LISTOP&quot;. To complicate matters, if a &quot;UNOP&quot; is actually a &quot;null&quot; op after optimization (see &quot;Compile pass 2: context propagation&quot;) it will still have children in accordance with its former type.</p>
<p>Finally, there is a &quot;LOGOP&quot;, or logic op. Like a &quot;LISTOP&quot;, this has one or more children, but it doesn't have an &quot;op_last&quot; field: so you have to follow &quot;op_first&quot; and then the &quot;OpSIBLING&quot; chain itself to find the last child. Instead it has an &quot;op_other&quot; field, which is comparable to the &quot;op_next&quot; field described below, and represents an alternate execution path. Operators like &quot;and&quot;, &quot;or&quot; and &quot;?&quot; are &quot;LOGOP&quot;s. Note that in general, &quot;op_other&quot; may not point to any of the direct children of the &quot;LOGOP&quot;.</p>
<p>Starting in version 5.21.2, perls built with the experimental define &quot;-DPERL_OP_PARENT&quot; add an extra boolean flag for each op, &quot;op_moresib&quot;. When not set, this indicates that this is the last op in an &quot;OpSIBLING&quot; chain. This frees up the &quot;op_sibling&quot; field on the last sibling to point back to the parent op. Under this build, that field is also renamed &quot;op_sibparent&quot; to reflect its joint role. The macro OpSIBLING(o) wraps this special behaviour, and always returns NULL on the last sibling. With this build the op_parent(o) function can be used to find the parent of any op. Thus for forward compatibility, you should always use the OpSIBLING(o) macro rather than accessing &quot;op_sibling&quot; directly.</p>
<p>Another way to examine the tree is to use a compiler back-end module, such as B::Concise.</p> <h3>Compile pass 1: check routines</h3>
<p>The tree is created by the compiler while <i>yacc</i> code feeds it the constructions it recognizes. Since <i>yacc</i> works bottom-up, so does the first pass of perl compilation.</p>
<p>What makes this pass interesting for perl developers is that some optimization may be performed on this pass. This is optimization by so-called &quot;check routines&quot;. The correspondence between node names and corresponding check routines is described in <i>opcode.pl</i> (do not forget to run &quot;make regen_headers&quot; if you modify this file).</p>
<p>A check routine is called when the node is fully constructed except for the execution-order thread. Since at this time there are no back-links to the currently constructed node, one can do most any operation to the top-level node, including freeing it and/or creating new nodes above/below it.</p>
<p>The check routine returns the node which should be inserted into the tree (if the top-level node was not modified, check routine returns its argument).</p>
<p>By convention, check routines have names &quot;ck_*&quot;. They are usually called from &quot;new*OP&quot; subroutines (or &quot;convert&quot;) (which in turn are called from <i>perly.y</i>).</p> <h3>Compile pass 1a: constant folding</h3>
<p>Immediately after the check routine is called the returned node is checked for being compile-time executable. If it is (the value is judged to be constant) it is immediately executed, and a <i>constant</i> node with the &quot;return value&quot; of the corresponding subtree is substituted instead. The subtree is deleted.</p>
<p>If constant folding was not performed, the execution-order thread is created.</p> <h3>Compile pass 2: context propagation</h3>
<p>When a context for a part of compile tree is known, it is propagated down through the tree. At this time the context can have 5 values (instead of 2 for runtime context): void, boolean, scalar, list, and lvalue. In contrast with the pass 1 this pass is processed from top to bottom: a node's context determines the context for its children.</p>
<p>Additional context-dependent optimizations are performed at this time. Since at this moment the compile tree contains back-references (via &quot;thread&quot; pointers), nodes cannot be <b>free()</b>d now. To allow optimized-away nodes at this stage, such nodes are <b>null()</b>ified instead of <b>free()</b>ing (i.e. their type is changed to OP_NULL).</p> <h3>Compile pass 3: peephole optimization</h3>
<p>After the compile tree for a subroutine (or for an &quot;eval&quot; or a file) is created, an additional pass over the code is performed. This pass is neither top-down nor bottom-up, but in the execution order (with additional complications for conditionals). Optimizations performed at this stage are subject to the same restrictions as in the pass 2.</p>
<p>Peephole optimizations are done by calling the function pointed to by the global variable &quot;PL_peepp&quot;. By default, &quot;PL_peepp&quot; just calls the function pointed to by the global variable &quot;PL_rpeepp&quot;. By default, that performs some basic op fixups and optimisations along the execution-order op chain, and recursively calls &quot;PL_rpeepp&quot; for each side chain of ops (resulting from conditionals). Extensions may provide additional optimisations or fixups, hooking into either the per-subroutine or recursive stage, like this:</p>

<pre>    static peep_t prev_peepp;
    static void my_peep(pTHX_ OP *o)
    {
        /* custom per-subroutine optimisation goes here */
        prev_peepp(aTHX_ o);
        /* custom per-subroutine optimisation may also go here */
    }
    BOOT:
        prev_peepp = PL_peepp;
        PL_peepp = my_peep;
    static peep_t prev_rpeepp;
    static void my_rpeep(pTHX_ OP *first)
    {
        OP *o = first, *t = first;
        for(; o = o-&gt;op_next, t = t-&gt;op_next) {
            /* custom per-op optimisation goes here */
            o = o-&gt;op_next;
            if (!o || o == t) break;
            /* custom per-op optimisation goes AND here */
        }
        prev_rpeepp(aTHX_ orig_o);
    }
    BOOT:
        prev_rpeepp = PL_rpeepp;
        PL_rpeepp = my_rpeep;
</pre> <h3>Pluggable runops</h3>
<p>The compile tree is executed in a runops function. There are two runops functions, in <i>run.c</i> and in <i>dump.c</i>. &quot;Perl_runops_debug&quot; is used with DEBUGGING and &quot;Perl_runops_standard&quot; is used otherwise. For fine control over the execution of the compile tree it is possible to provide your own runops function.</p>
<p>It's probably best to copy one of the existing runops functions and change it to suit your needs. Then, in the BOOT section of your XS file, add the line:</p>

<pre>  PL_runops = my_runops;
</pre>
<p>This function should be as efficient as possible to keep your programs running as fast as possible.</p> <h3>Compile-time scope hooks</h3>
<p>As of perl 5.14 it is possible to hook into the compile-time lexical scope mechanism using &quot;Perl_blockhook_register&quot;. This is used like this:</p>

<pre>    STATIC void my_start_hook(pTHX_ int full);
    STATIC BHK my_hooks;
    BOOT:
        BhkENTRY_set(&amp;my_hooks, bhk_start, my_start_hook);
        Perl_blockhook_register(aTHX_ &amp;my_hooks);
</pre>
<p>This will arrange to have &quot;my_start_hook&quot; called at the start of compiling every lexical scope. The available hooks are:</p>
<dl> 
<dt>&quot;void bhk_start(pTHX_ int full)&quot;</dt> 
<dd>This is called just after starting a new lexical scope. Note that Perl code like  <pre>    if ($x) { ... }
    </pre> <p>creates two scopes: the first starts at the &quot;(&quot; and has &quot;full == 1&quot;, the second starts at the &quot;{&quot; and has &quot;full == 0&quot;. Both end at the &quot;}&quot;, so calls to &quot;start&quot; and &quot;pre&quot;/&quot;post_end&quot; will match. Anything pushed onto the save stack by this hook will be popped just before the scope ends (between the &quot;pre_&quot; and &quot;post_end&quot; hooks, in fact).</p> </dd> 
<dt>&quot;void bhk_pre_end(pTHX_ OP **o)&quot;</dt> 
<dd>This is called at the end of a lexical scope, just before unwinding the stack. <i>o</i> is the root of the optree representing the scope; it is a double pointer so you can replace the OP if you need to.</dd> 
<dt>&quot;void bhk_post_end(pTHX_ OP **o)&quot;</dt> 
<dd>This is called at the end of a lexical scope, just after unwinding the stack. <i>o</i> is as above. Note that it is possible for calls to &quot;pre_&quot; and &quot;post_end&quot; to nest, if there is something on the save stack that calls string eval.</dd> 
<dt>&quot;void bhk_eval(pTHX_ OP *const o)&quot;</dt> 
<dd>This is called just before starting to compile an &quot;eval STRING&quot;, &quot;do FILE&quot;, &quot;require&quot; or &quot;use&quot;, after the eval has been set up. <i>o</i> is the OP that requested the eval, and will normally be an &quot;OP_ENTEREVAL&quot;, &quot;OP_DOFILE&quot; or &quot;OP_REQUIRE&quot;.</dd>
</dl>
<p>Once you have your hook functions, you need a &quot;BHK&quot; structure to put them in. It's best to allocate it statically, since there is no way to free it once it's registered. The function pointers should be inserted into this structure using the &quot;BhkENTRY_set&quot; macro, which will also set flags indicating which entries are valid. If you do need to allocate your &quot;BHK&quot; dynamically for some reason, be sure to zero it before you start.</p>
<p>Once registered, there is no mechanism to switch these hooks off, so if that is necessary you will need to do this yourself. An entry in &quot;%^H&quot; is probably the best way, so the effect is lexically scoped; however it is also possible to use the &quot;BhkDISABLE&quot; and &quot;BhkENABLE&quot; macros to temporarily switch entries on and off. You should also be aware that generally speaking at least one scope will have opened before your extension is loaded, so you will see some &quot;pre&quot;/&quot;post_end&quot; pairs that didn't have a matching &quot;start&quot;.</p> <h2>Examining internal data structures with the &quot;dump&quot; functions</h2>
<p>To aid debugging, the source file <i>dump.c</i> contains a number of functions which produce formatted output of internal data structures.</p>
<p>The most commonly used of these functions is &quot;Perl_sv_dump&quot;; it's used for dumping SVs, AVs, HVs, and CVs. The &quot;Devel::Peek&quot; module calls &quot;sv_dump&quot; to produce debugging output from Perl-space, so users of that module should already be familiar with its format.</p>
<p>&quot;Perl_op_dump&quot; can be used to dump an &quot;OP&quot; structure or any of its derivatives, and produces output similar to &quot;perl -Dx&quot;; in fact, &quot;Perl_dump_eval&quot; will dump the main root of the code being evaluated, exactly like &quot;-Dx&quot;.</p>
<p>Other useful functions are &quot;Perl_dump_sub&quot;, which turns a &quot;GV&quot; into an op tree, &quot;Perl_dump_packsubs&quot; which calls &quot;Perl_dump_sub&quot; on all the subroutines in a package like so: (Thankfully, these are all xsubs, so there is no op tree)</p>

<pre>    (gdb) print Perl_dump_packsubs(PL_defstash)
    SUB attributes::bootstrap = (xsub 0x811fedc 0)
    SUB UNIVERSAL::can = (xsub 0x811f50c 0)
    SUB UNIVERSAL::isa = (xsub 0x811f304 0)
    SUB UNIVERSAL::VERSION = (xsub 0x811f7ac 0)
    SUB DynaLoader::boot_DynaLoader = (xsub 0x805b188 0)
</pre>
<p>and &quot;Perl_dump_all&quot;, which dumps all the subroutines in the stash and the op tree of the main root.</p> <h2>How multiple interpreters and concurrency are supported</h2> <h3>Background and MULTIPLICITY</h3>
<p>The Perl interpreter can be regarded as a closed box: it has an API for feeding it code or otherwise making it do things, but it also has functions for its own use. This smells a lot like an object, and there is a way for you to build Perl so that you can have multiple interpreters, with one interpreter represented either as a C structure, or inside a thread-specific structure. These structures contain all the context, the state of that interpreter.</p>
<p>The macro that controls the major Perl build flavor is MULTIPLICITY. The MULTIPLICITY build has a C structure that packages all the interpreter state, which is being passed to various perl functions as a &quot;hidden&quot; first argument. MULTIPLICITY makes multi-threaded perls possible (with the ithreads threading model, related to the macro USE_ITHREADS.)</p>
<p>PERL_IMPLICIT_CONTEXT is a legacy synonym for MULTIPLICITY.</p>
<p>To see whether you have non-const data you can use a BSD (or GNU) compatible &quot;nm&quot;:</p>

<pre>  nm libperl.a | grep -v ' [TURtr] '
</pre>
<p>If this displays any &quot;D&quot; or &quot;d&quot; symbols (or possibly &quot;C&quot; or &quot;c&quot;), you have non-const data. The symbols the &quot;grep&quot; removed are as follows: &quot;Tt&quot; are <i>text</i>, or code, the &quot;Rr&quot; are <i>read-only</i> (const) data, and the &quot;U&quot; is &lt;undefined&gt;, external symbols referred to.</p>
<p>The test <i>t/porting/libperl.t</i> does this kind of symbol sanity checking on &quot;libperl.a&quot;.</p>
<p>All this obviously requires a way for the Perl internal functions to be either subroutines taking some kind of structure as the first argument, or subroutines taking nothing as the first argument. To enable these two very different ways of building the interpreter, the Perl source (as it does in so many other situations) makes heavy use of macros and subroutine naming conventions.</p>
<p>First problem: deciding which functions will be public API functions and which will be private. All functions whose names begin &quot;S_&quot; are private (think &quot;S&quot; for &quot;secret&quot; or &quot;static&quot;). All other functions begin with &quot;Perl_&quot;, but just because a function begins with &quot;Perl_&quot; does not mean it is part of the API. (See &quot;Internal Functions&quot;.) The easiest way to be <b>sure</b> a function is part of the API is to find its entry in perlapi. If it exists in perlapi, it's part of the API. If it doesn't, and you think it should be (i.e., you need it for your extension), submit an issue at &lt;https://github.com/Perl/perl5/issues&gt; explaining why you think it should be.</p>
<p>Second problem: there must be a syntax so that the same subroutine declarations and calls can pass a structure as their first argument, or pass nothing. To solve this, the subroutines are named and declared in a particular way. Here's a typical start of a static function used within the Perl guts:</p>

<pre>  STATIC void
  S_incline(pTHX_ char *s)
</pre>
<p>STATIC becomes &quot;static&quot; in C, and may be #define'd to nothing in some configurations in the future.</p>
<p>A public function (i.e. part of the internal API, but not necessarily sanctioned for use in extensions) begins like this:</p>

<pre>  void
  Perl_sv_setiv(pTHX_ SV* dsv, IV num)
</pre>
<p>&quot;pTHX_&quot; is one of a number of macros (in <i>perl.h</i>) that hide the details of the interpreter's context. THX stands for &quot;thread&quot;, &quot;this&quot;, or &quot;thingy&quot;, as the case may be. (And no, George Lucas is not involved. :-) The first character could be 'p' for a <b>p</b>rototype, 'a' for <b>a</b>rgument, or 'd' for <b>d</b>eclaration, so we have &quot;pTHX&quot;, &quot;aTHX&quot; and &quot;dTHX&quot;, and their variants.</p>
<p>When Perl is built without options that set MULTIPLICITY, there is no first argument containing the interpreter's context. The trailing underscore in the pTHX_ macro indicates that the macro expansion needs a comma after the context argument because other arguments follow it. If MULTIPLICITY is not defined, pTHX_ will be ignored, and the subroutine is not prototyped to take the extra argument. The form of the macro without the trailing underscore is used when there are no additional explicit arguments.</p>
<p>When a core function calls another, it must pass the context. This is normally hidden via macros. Consider &quot;sv_setiv&quot;. It expands into something like this:</p>

<pre>    #ifdef MULTIPLICITY
      #define sv_setiv(a,b)      Perl_sv_setiv(aTHX_ a, b)
      /* can't do this for vararg functions, see below */
    #else
      #define sv_setiv           Perl_sv_setiv
    #endif
</pre>
<p>This works well, and means that XS authors can gleefully write:</p>

<pre>    sv_setiv(foo, bar);
</pre>
<p>and still have it work under all the modes Perl could have been compiled with.</p>
<p>This doesn't work so cleanly for varargs functions, though, as macros imply that the number of arguments is known in advance. Instead we either need to spell them out fully, passing &quot;aTHX_&quot; as the first argument (the Perl core tends to do this with functions like Perl_warner), or use a context-free version.</p>
<p>The context-free version of Perl_warner is called Perl_warner_nocontext, and does not take the extra argument. Instead it does &quot;dTHX;&quot; to get the context from thread-local storage. We &quot;#define warner Perl_warner_nocontext&quot; so that extensions get source compatibility at the expense of performance. (Passing an arg is cheaper than grabbing it from thread-local storage.)</p>
<p>You can ignore [pad]THXx when browsing the Perl headers/sources. Those are strictly for use within the core. Extensions and embedders need only be aware of [pad]THX.</p> <h3>So what happened to dTHR?</h3>
<p>&quot;dTHR&quot; was introduced in perl 5.005 to support the older thread model. The older thread model now uses the &quot;THX&quot; mechanism to pass context pointers around, so &quot;dTHR&quot; is not useful any more. Perl 5.6.0 and later still have it for backward source compatibility, but it is defined to be a no-op.</p> <h3>How do I use all this in extensions?</h3>
<p>See also &quot;Dealing with embedded perls and threads&quot; in perlclib.</p>
<p>When Perl is built with MULTIPLICITY, extensions that call any functions in the Perl API will need to pass the initial context argument somehow. The kicker is that you will need to write it in such a way that the extension still compiles when Perl hasn't been built with MULTIPLICITY enabled.</p>
<p>There are three ways to do this. First, the easy but inefficient way, which is also the default, in order to maintain source compatibility with extensions: whenever <i>XSUB.h</i> is #included, it redefines the aTHX and aTHX_ macros to call a function that will return the context. Thus, something like:</p>

<pre>        sv_setiv(sv, num);
</pre>
<p>in your extension will translate to this when MULTIPLICITY is in effect:</p>

<pre>        Perl_sv_setiv(Perl_get_context(), sv, num);
</pre>
<p>or to this otherwise:</p>

<pre>        Perl_sv_setiv(sv, num);
</pre>
<p>You don't have to do anything new in your extension to get this; since the Perl library provides <b>Perl_get_context()</b>, it will all just work.</p>
<p>The second, more efficient way is to use the following template for your Foo.xs:</p>

<pre>        #define PERL_NO_GET_CONTEXT     /* we want efficiency */
        #include &quot;EXTERN.h&quot;
        #include &quot;perl.h&quot;
        #include &quot;XSUB.h&quot;
        STATIC void my_private_function(int arg1, int arg2);
        STATIC void
        my_private_function(int arg1, int arg2)
        {
            dTHX;       /* fetch context */
            ... call many Perl API functions ...
        }
        [... etc ...]
        MODULE = Foo            PACKAGE = Foo
        /* typical XSUB */
        void
        my_xsub(arg)
                int arg
            CODE:
                my_private_function(arg, 10);
</pre>
<p>Note that the only two changes from the normal way of writing an extension is the addition of a &quot;#define PERL_NO_GET_CONTEXT&quot; before including the Perl headers, followed by a &quot;dTHX;&quot; declaration at the start of every function that will call the Perl API. (You'll know which functions need this, because the C compiler will complain that there's an undeclared identifier in those functions.) No changes are needed for the XSUBs themselves, because the <b>XS()</b> macro is correctly defined to pass in the implicit context if needed.</p>
<p>The third, even more efficient way is to ape how it is done within the Perl guts:</p>

<pre>        #define PERL_NO_GET_CONTEXT     /* we want efficiency */
        #include &quot;EXTERN.h&quot;
        #include &quot;perl.h&quot;
        #include &quot;XSUB.h&quot;
        /* pTHX_ only needed for functions that call Perl API */
        STATIC void my_private_function(pTHX_ int arg1, int arg2);
        STATIC void
        my_private_function(pTHX_ int arg1, int arg2)
        {
            /* dTHX; not needed here, because THX is an argument */
            ... call Perl API functions ...
        }
        [... etc ...]
        MODULE = Foo            PACKAGE = Foo
        /* typical XSUB */
        void
        my_xsub(arg)
                int arg
            CODE:
                my_private_function(aTHX_ arg, 10);
</pre>
<p>This implementation never has to fetch the context using a function call, since it is always passed as an extra argument. Depending on your needs for simplicity or efficiency, you may mix the previous two approaches freely.</p>
<p>Never add a comma after &quot;pTHX&quot; yourself--always use the form of the macro with the underscore for functions that take explicit arguments, or the form without the argument for functions with no explicit arguments.</p> <h3>Should I do anything special if I call perl from multiple threads?</h3>
<p>If you create interpreters in one thread and then proceed to call them in another, you need to make sure perl's own Thread Local Storage (TLS) slot is initialized correctly in each of those threads.</p>
<p>The &quot;perl_alloc&quot; and &quot;perl_clone&quot; API functions will automatically set the TLS slot to the interpreter they created, so that there is no need to do anything special if the interpreter is always accessed in the same thread that created it, and that thread did not create or call any other interpreters afterwards. If that is not the case, you have to set the TLS slot of the thread before calling any functions in the Perl API on that particular interpreter. This is done by calling the &quot;PERL_SET_CONTEXT&quot; macro in that thread as the first thing you do:</p>

<pre>        /* do this before doing anything else with some_perl */
        PERL_SET_CONTEXT(some_perl);
        ... other Perl API calls on some_perl go here ...
</pre>
<p>(You can always get the current context via &quot;PERL_GET_CONTEXT&quot;.)</p> <h3>Future Plans and PERL_IMPLICIT_SYS</h3>
<p>Just as MULTIPLICITY provides a way to bundle up everything that the interpreter knows about itself and pass it around, so too are there plans to allow the interpreter to bundle up everything it knows about the environment it's running on. This is enabled with the PERL_IMPLICIT_SYS macro. Currently it only works with USE_ITHREADS on Windows.</p>
<p>This allows the ability to provide an extra pointer (called the &quot;host&quot; environment) for all the system calls. This makes it possible for all the system stuff to maintain their own state, broken down into seven C structures. These are thin wrappers around the usual system calls (see <i>win32/perllib.c</i>) for the default perl executable, but for a more ambitious host (like the one that would do <b>fork()</b> emulation) all the extra work needed to pretend that different interpreters are actually different &quot;processes&quot;, would be done here.</p>
<p>The Perl engine/interpreter and the host are orthogonal entities. There could be one or more interpreters in a process, and one or more &quot;hosts&quot;, with free association between them.</p> <h2>Internal Functions</h2>
<p>All of Perl's internal functions which will be exposed to the outside world are prefixed by &quot;Perl_&quot; so that they will not conflict with XS functions or functions used in a program in which Perl is embedded. Similarly, all global variables begin with &quot;PL_&quot;. (By convention, static functions start with &quot;S_&quot;.)</p>
<p>Inside the Perl core (&quot;PERL_CORE&quot; defined), you can get at the functions either with or without the &quot;Perl_&quot; prefix, thanks to a bunch of defines that live in <i>embed.h</i>. Note that extension code should <i>not</i> set &quot;PERL_CORE&quot;; this exposes the full perl internals, and is likely to cause breakage of the XS in each new perl release.</p>
<p>The file <i>embed.h</i> is generated automatically from <i>embed.pl</i> and <i>embed.fnc</i>. <i>embed.pl</i> also creates the prototyping header files for the internal functions, generates the documentation and a lot of other bits and pieces. It's important that when you add a new function to the core or change an existing one, you change the data in the table in <i>embed.fnc</i> as well. Here's a sample entry from that table:</p>

<pre>    Apd |SV**   |av_fetch   |AV* ar|I32 key|I32 lval
</pre>
<p>The first column is a set of flags, the second column the return type, the third column the name. Columns after that are the arguments. The flags are documented at the top of <i>embed.fnc</i>.</p>
<p>If you edit <i>embed.pl</i> or <i>embed.fnc</i>, you will need to run &quot;make regen_headers&quot; to force a rebuild of <i>embed.h</i> and other auto-generated files.</p> <h3>Formatted Printing of IVs, UVs, and NVs</h3>
<p>If you are printing IVs, UVs, or NVS instead of the <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3) style formatting codes like %d, %ld, %f, you should use the following macros for portability</p>

<pre>        IVdf            IV in decimal
        UVuf            UV in decimal
        UVof            UV in octal
        UVxf            UV in hexadecimal
        NVef            NV %e-like
        NVff            NV %f-like
        NVgf            NV %g-like
</pre>
<p>These will take care of 64-bit integers and long doubles. For example:</p>

<pre>        printf(&quot;IV is %&quot; IVdf &quot;\n&quot;, iv);
</pre>
<p>The &quot;IVdf&quot; will expand to whatever is the correct format for the IVs. Note that the spaces are required around the format in case the code is compiled with C++, to maintain compliance with its standard.</p>
<p>Note that there are different &quot;long doubles&quot;: Perl will use whatever the compiler has.</p>
<p>If you are printing addresses of pointers, use %p or UVxf combined with <b>PTR2UV()</b>.</p> <h3>Formatted Printing of SVs</h3>
<p>The contents of SVs may be printed using the &quot;SVf&quot; format, like so:</p>

<pre> Perl_croak(aTHX_ &quot;This croaked because: %&quot; SVf &quot;\n&quot;, SVfARG(err_msg))
</pre>
<p>where &quot;err_msg&quot; is an SV.</p>
<p>Not all scalar types are printable. Simple values certainly are: one of IV, UV, NV, or PV. Also, if the SV is a reference to some value, either it will be dereferenced and the value printed, or information about the type of that value and its address are displayed. The results of printing any other type of SV are undefined and likely to lead to an interpreter crash. NVs are printed using a %g-ish format.</p>
<p>Note that the spaces are required around the &quot;SVf&quot; in case the code is compiled with C++, to maintain compliance with its standard.</p>
<p>Note that any filehandle being printed to under UTF-8 must be expecting UTF-8 in order to get good results and avoid Wide-character warnings. One way to do this for typical filehandles is to invoke perl with the &quot;-C&quot; parameter. (See &quot;-C [number/list]&quot; in perlrun.</p>
<p>You can use this to concatenate two scalars:</p>

<pre> SV *var1 = get_sv(&quot;var1&quot;, GV_ADD);
 SV *var2 = get_sv(&quot;var2&quot;, GV_ADD);
 SV *var3 = newSVpvf(&quot;var1=%&quot; SVf &quot; and var2=%&quot; SVf,
                     SVfARG(var1), SVfARG(var2));
</pre>
<p>&quot;SVf_QUOTEDPREFIX&quot; is similar to &quot;SVf&quot; except that it restricts the number of the characters printed, showing at most the first &quot;PERL_QUOTEDPREFIX_LEN&quot; characters of the argument, and rendering it with double quotes and with the contents escaped using double quoted string escaping rules. If the string is longer than this then ellipses &quot;...&quot; will be appended after the trailing quote. This is intended for error messages where the string is assumed to be a class name.</p>
<p>&quot;HvNAMEf&quot; and &quot;HvNAMEf_QUOTEDPREFIX&quot; are similar to &quot;SVf&quot; except they extract the string, length and utf8 flags from the argument using the HvNAME(), HvNAMELEN(), HvNAMEUTF8() macros. This is intended for stringifying a class name directly from an stash HV.</p> <h3>Formatted Printing of Strings</h3>
<p>If you just want the bytes printed in a 7bit NUL-terminated string, you can just use %s (assuming they are all really only 7bit). But if there is a possibility the value will be encoded as UTF-8 or contains bytes above 0x7F (and therefore 8bit), you should instead use the &quot;UTF8f&quot; format. And as its parameter, use the UTF8fARG() macro:</p>

<pre> chr * msg;
 /* U+2018: \xE2\x80\x98 LEFT SINGLE QUOTATION MARK
    U+2019: \xE2\x80\x99 RIGHT SINGLE QUOTATION MARK */
 if (can_utf8)
   msg = &quot;\xE2\x80\x98Uses fancy quotes\xE2\x80\x99&quot;;
 else
   msg = &quot;'Uses simple quotes'&quot;;
 Perl_croak(aTHX_ &quot;The message is: %&quot; UTF8f &quot;\n&quot;,
                  UTF8fARG(can_utf8, strlen(msg), msg));
</pre>
<p>The first parameter to &quot;UTF8fARG&quot; is a boolean: 1 if the string is in UTF-8; 0 if string is in native byte encoding (Latin1). The second parameter is the number of bytes in the string to print. And the third and final parameter is a pointer to the first byte in the string.</p>
<p>Note that any filehandle being printed to under UTF-8 must be expecting UTF-8 in order to get good results and avoid Wide-character warnings. One way to do this for typical filehandles is to invoke perl with the &quot;-C&quot; parameter. (See &quot;-C [number/list]&quot; in perlrun.</p> <h3>Formatted Printing of &quot;Size_t&quot; and &quot;SSize_t&quot;</h3>
<p>The most general way to do this is to cast them to a UV or IV, and print as in the previous section.</p>
<p>But if you're using PerlIO_printf(), it's less typing and visual clutter to use the %z length modifier (for <i>siZe</i>):</p>

<pre>        PerlIO_printf(&quot;STRLEN is %zu\n&quot;, len);
</pre>
<p>This modifier is not portable, so its use should be restricted to PerlIO_printf().</p> <h3>Formatted Printing of &quot;Ptrdiff_t&quot;, &quot;intmax_t&quot;, &quot;short&quot; and other special sizes</h3>
<p>There are modifiers for these special situations if you are using PerlIO_printf(). See &quot;size&quot; in perlfunc.</p> <h3>Pointer-To-Integer and Integer-To-Pointer</h3>
<p>Because pointer size does not necessarily equal integer size, use the follow macros to do it right.</p>

<pre>        PTR2UV(pointer)
        PTR2IV(pointer)
        PTR2NV(pointer)
        INT2PTR(pointertotype, integer)
</pre>
<p>For example:</p>

<pre>        IV  iv = ...;
        SV *sv = INT2PTR(SV*, iv);
</pre>
<p>and</p>

<pre>        AV *av = ...;
        UV  uv = PTR2UV(av);
</pre>
<p>There are also</p>

<pre> PTR2nat(pointer)   /* pointer to integer of PTRSIZE */
 PTR2ul(pointer)    /* pointer to unsigned long (unsafe) */
</pre>
<p><b>PTR2ul()</b> is unsafe, since a pointer may be larger than unsigned long.</p>
<p>And &quot;PTRV&quot; which gives the native type for an integer the same size as pointers, such as &quot;unsigned&quot; or &quot;unsigned long&quot;.</p> <h3>Exception Handling</h3>
<p>There are a couple of macros to do very basic exception handling in XS modules. You have to define &quot;NO_XSLOCKS&quot; before including <i>XSUB.h</i> to be able to use these macros:</p>

<pre>        #define NO_XSLOCKS
        #include &quot;XSUB.h&quot;
</pre>
<p>You can use these macros if you call code that may croak, but you need to do some cleanup before giving control back to Perl. For example:</p>

<pre>        dXCPT;    /* set up necessary variables */
        XCPT_TRY_START {
          code_that_may_croak();
        } XCPT_TRY_END
        XCPT_CATCH
        {
          /* do cleanup here */
          XCPT_RETHROW;
        }
</pre>
<p>Note that you always have to rethrow an exception that has been caught. Using these macros, it is not possible to just catch the exception and ignore it. If you have to ignore the exception, you have to use the &quot;call_*&quot; function.</p>
<p>The advantage of using the above macros is that you don't have to setup an extra function for &quot;call_*&quot;, and that using these macros is faster than using &quot;call_*&quot;.</p> <h3>Source Documentation</h3>
<p>There's an effort going on to document the internal functions and automatically produce reference manuals from them -- perlapi is one such manual which details all the functions which are available to XS writers. perlintern is the autogenerated manual for the functions which are not part of the API and are supposedly for internal use only.</p>
<p>Source documentation is created by putting POD comments into the C source, like this:</p>

<pre> /*
 =for apidoc sv_setiv
 Copies an integer into the given SV.  Does not handle 'set' magic.  See
 L&lt;perlapi/sv_setiv_mg&gt;.
 =cut
 */
</pre>
<p>Please try and supply some documentation if you add functions to the Perl core.</p> <h3>Backwards compatibility</h3>
<p>The Perl API changes over time. New functions are added or the interfaces of existing functions are changed. The &quot;Devel::PPPort&quot; module tries to provide compatibility code for some of these changes, so XS writers don't have to code it themselves when supporting multiple versions of Perl.</p>
<p>&quot;Devel::PPPort&quot; generates a C header file <i>ppport.h</i> that can also be run as a Perl script. To generate <i>ppport.h</i>, run:</p>

<pre>    perl -MDevel::PPPort -eDevel::PPPort::WriteFile
</pre>
<p>Besides checking existing XS code, the script can also be used to retrieve compatibility information for various API calls using the &quot;--api-info&quot; command line switch. For example:</p>

<pre>  % perl ppport.h --api-info=sv_magicext
</pre>
<p>For details, see &quot;perldoc ppport.h&quot;.</p> <h2>Unicode Support</h2>
<p>Perl 5.6.0 introduced Unicode support. It's important for porters and XS writers to understand this support and make sure that the code they write does not corrupt Unicode data.</p> <h3>What <b>is</b> Unicode, anyway?</h3>
<p>In the olden, less enlightened times, we all used to use ASCII. Most of us did, anyway. The big problem with ASCII is that it's American. Well, no, that's not actually the problem; the problem is that it's not particularly useful for people who don't use the Roman alphabet. What used to happen was that particular languages would stick their own alphabet in the upper range of the sequence, between 128 and 255. Of course, we then ended up with plenty of variants that weren't quite ASCII, and the whole point of it being a standard was lost.</p>
<p>Worse still, if you've got a language like Chinese or Japanese that has hundreds or thousands of characters, then you really can't fit them into a mere 256, so they had to forget about ASCII altogether, and build their own systems using pairs of numbers to refer to one character.</p>
<p>To fix this, some people formed Unicode, Inc. and produced a new character set containing all the characters you can possibly think of and more. There are several ways of representing these characters, and the one Perl uses is called UTF-8. UTF-8 uses a variable number of bytes to represent a character. You can learn more about Unicode and Perl's Unicode model in perlunicode.</p>
<p>(On EBCDIC platforms, Perl uses instead UTF-EBCDIC, which is a form of UTF-8 adapted for EBCDIC platforms. Below, we just talk about UTF-8. UTF-EBCDIC is like UTF-8, but the details are different. The macros hide the differences from you, just remember that the particular numbers and bit patterns presented below will differ in UTF-EBCDIC.)</p> <h3>How can I recognise a UTF-8 string?</h3>
<p>You can't. This is because UTF-8 data is stored in bytes just like non-UTF-8 data. The Unicode character 200, (0xC8 for you hex types) capital E with a grave accent, is represented by the two bytes &quot;v196.172&quot;. Unfortunately, the non-Unicode string &quot;chr(196).chr(172)&quot; has that byte sequence as well. So you can't tell just by looking -- this is what makes Unicode input an interesting problem.</p>
<p>In general, you either have to know what you're dealing with, or you have to guess. The API function &quot;is_utf8_string&quot; can help; it'll tell you if a string contains only valid UTF-8 characters, and the chances of a non-UTF-8 string looking like valid UTF-8 become very small very quickly with increasing string length. On a character-by-character basis, &quot;isUTF8_CHAR&quot; will tell you whether the current character in a string is valid UTF-8.</p> <h3>How does UTF-8 represent Unicode characters?</h3>
<p>As mentioned above, UTF-8 uses a variable number of bytes to store a character. Characters with values 0...127 are stored in one byte, just like good ol' ASCII. Character 128 is stored as &quot;v194.128&quot;; this continues up to character 191, which is &quot;v194.191&quot;. Now we've run out of bits (191 is binary 10111111) so we move on; character 192 is &quot;v195.128&quot;. And so it goes on, moving to three bytes at character 2048. &quot;Unicode Encodings&quot; in perlunicode has pictures of how this works.</p>
<p>Assuming you know you're dealing with a UTF-8 string, you can find out how long the first character in it is with the &quot;UTF8SKIP&quot; macro:</p>

<pre>    char *utf = &quot;\305\233\340\240\201&quot;;
    I32 len;
    len = UTF8SKIP(utf); /* len is 2 here */
    utf += len;
    len = UTF8SKIP(utf); /* len is 3 here */
</pre>
<p>Another way to skip over characters in a UTF-8 string is to use &quot;utf8_hop&quot;, which takes a string and a number of characters to skip over. You're on your own about bounds checking, though, so don't use it lightly.</p>
<p>All bytes in a multi-byte UTF-8 character will have the high bit set, so you can test if you need to do something special with this character like this (the UTF8_IS_INVARIANT() is a macro that tests whether the byte is encoded as a single byte even in UTF-8):</p>

<pre>    U8 *utf;     /* Initialize this to point to the beginning of the
                    sequence to convert */
    U8 *utf_end; /* Initialize this to 1 beyond the end of the sequence
                    pointed to by 'utf' */
    UV uv;       /* Returned code point; note: a UV, not a U8, not a
                    char */
    STRLEN len; /* Returned length of character in bytes */
    if (!UTF8_IS_INVARIANT(*utf))
        /* Must treat this as UTF-8 */
        uv = utf8_to_uvchr_buf(utf, utf_end, &amp;len);
    else
        /* OK to treat this character as a byte */
        uv = *utf;
</pre>
<p>You can also see in that example that we use &quot;utf8_to_uvchr_buf&quot; to get the value of the character; the inverse function &quot;uvchr_to_utf8&quot; is available for putting a UV into UTF-8:</p>

<pre>    if (!UVCHR_IS_INVARIANT(uv))
        /* Must treat this as UTF8 */
        utf8 = uvchr_to_utf8(utf8, uv);
    else
        /* OK to treat this character as a byte */
        *utf8++ = uv;
</pre>
<p>You <b>must</b> convert characters to UVs using the above functions if you're ever in a situation where you have to match UTF-8 and non-UTF-8 characters. You may not skip over UTF-8 characters in this case. If you do this, you'll lose the ability to match hi-bit non-UTF-8 characters; for instance, if your UTF-8 string contains &quot;v196.172&quot;, and you skip that character, you can never match a chr(200) in a non-UTF-8 string. So don't do that!</p>
<p>(Note that we don't have to test for invariant characters in the examples above. The functions work on any well-formed UTF-8 input. It's just that it's faster to avoid the function overhead when it's not needed.)</p> <h3>How does Perl store UTF-8 strings?</h3>
<p>Currently, Perl deals with UTF-8 strings and non-UTF-8 strings slightly differently. A flag in the SV, &quot;SVf_UTF8&quot;, indicates that the string is internally encoded as UTF-8. Without it, the byte value is the codepoint number and vice versa. This flag is only meaningful if the SV is &quot;SvPOK&quot; or immediately after stringification via &quot;SvPV&quot; or a similar macro. You can check and manipulate this flag with the following macros:</p>

<pre>    SvUTF8(sv)
    SvUTF8_on(sv)
    SvUTF8_off(sv)
</pre>
<p>This flag has an important effect on Perl's treatment of the string: if UTF-8 data is not properly distinguished, regular expressions, &quot;length&quot;, &quot;substr&quot; and other string handling operations will have undesirable (wrong) results.</p>
<p>The problem comes when you have, for instance, a string that isn't flagged as UTF-8, and contains a byte sequence that could be UTF-8 -- especially when combining non-UTF-8 and UTF-8 strings.</p>
<p>Never forget that the &quot;SVf_UTF8&quot; flag is separate from the PV value; you need to be sure you don't accidentally knock it off while you're manipulating SVs. More specifically, you cannot expect to do this:</p>

<pre>    SV *sv;
    SV *nsv;
    STRLEN len;
    char *p;
    p = SvPV(sv, len);
    frobnicate(p);
    nsv = newSVpvn(p, len);
</pre>
<p>The &quot;char*&quot; string does not tell you the whole story, and you can't copy or reconstruct an SV just by copying the string value. Check if the old SV has the UTF8 flag set (<i>after</i> the &quot;SvPV&quot; call), and act accordingly:</p>

<pre>    p = SvPV(sv, len);
    is_utf8 = SvUTF8(sv);
    frobnicate(p, is_utf8);
    nsv = newSVpvn(p, len);
    if (is_utf8)
        SvUTF8_on(nsv);
</pre>
<p>In the above, your &quot;frobnicate&quot; function has been changed to be made aware of whether or not it's dealing with UTF-8 data, so that it can handle the string appropriately.</p>
<p>Since just passing an SV to an XS function and copying the data of the SV is not enough to copy the UTF8 flags, even less right is just passing a &quot;char *&quot; to an XS function.</p>
<p>For full generality, use the &quot;DO_UTF8&quot; macro to see if the string in an SV is to be <i>treated</i> as UTF-8. This takes into account if the call to the XS function is being made from within the scope of &quot;use bytes&quot;. If so, the underlying bytes that comprise the UTF-8 string are to be exposed, rather than the character they represent. But this pragma should only really be used for debugging and perhaps low-level testing at the byte level. Hence most XS code need not concern itself with this, but various areas of the perl core do need to support it.</p>
<p>And this isn't the whole story. Starting in Perl v5.12, strings that aren't encoded in UTF-8 may also be treated as Unicode under various conditions (see &quot;ASCII Rules versus Unicode Rules&quot; in perlunicode). This is only really a problem for characters whose ordinals are between 128 and 255, and their behavior varies under ASCII versus Unicode rules in ways that your code cares about (see &quot;The &quot;Unicode Bug&quot;&quot; in perlunicode). There is no published API for dealing with this, as it is subject to change, but you can look at the code for &quot;pp_lc&quot; in <i>pp.c</i> for an example as to how it's currently done.</p> <h3>How do I pass a Perl string to a C library?</h3>
<p>A Perl string, conceptually, is an opaque sequence of code points. Many C libraries expect their inputs to be &quot;classical&quot; C strings, which are arrays of octets 1-255, terminated with a NUL byte. Your job when writing an interface between Perl and a C library is to define the mapping between Perl and that library.</p>
<p>Generally speaking, &quot;SvPVbyte&quot; and related macros suit this task well. These assume that your Perl string is a &quot;byte string&quot;, i.e., is either raw, undecoded input into Perl or is pre-encoded to, e.g., UTF-8.</p>
<p>Alternatively, if your C library expects UTF-8 text, you can use &quot;SvPVutf8&quot; and related macros. This has the same effect as encoding to UTF-8 then calling the corresponding &quot;SvPVbyte&quot;-related macro.</p>
<p>Some C libraries may expect other encodings (e.g., UTF-16LE). To give Perl strings to such libraries you must either do that encoding in Perl then use &quot;SvPVbyte&quot;, or use an intermediary C library to convert from however Perl stores the string to the desired encoding.</p>
<p>Take care also that NULs in your Perl string don't confuse the C library. If possible, give the string's length to the C library; if that's not possible, consider rejecting strings that contain NUL bytes.</p>
<p><i>What about </i><i>&quot;SvPV&quot;</i><i>, </i><i>&quot;SvPV_nolen&quot;</i><i>, etc.?</i></p>
<p>Consider a 3-character Perl string &quot;$foo = &quot;\x64\x78\x8c&quot;&quot;. Perl can store these 3 characters either of two ways:</p>
<ul> <li>bytes: 0x64 0x78 0x8c</li> <li>UTF-8: 0x64 0x78 0xc2 0x8c</li>
</ul>
<p>Now let's say you convert $foo to a C string thus:</p>

<pre>    STRLEN strlen;
    char *str = SvPV(foo_sv, strlen);
</pre>
<p>At this point &quot;str&quot; could point to a 3-byte C string or a 4-byte one.</p>
<p>Generally speaking, we want &quot;str&quot; to be the same regardless of how Perl stores $foo, so the ambiguity here is undesirable. &quot;SvPVbyte&quot; and &quot;SvPVutf8&quot; solve that by giving predictable output: use &quot;SvPVbyte&quot; if your C library expects byte strings, or &quot;SvPVutf8&quot; if it expects UTF-8.</p>
<p>If your C library happens to support both encodings, then &quot;SvPV&quot;--always in tandem with lookups to &quot;SvUTF8&quot;!--may be safe and (slightly) more efficient.</p>
<p><b>TESTING</b> <b>TIP:</b> Use utf8's &quot;upgrade&quot; and &quot;downgrade&quot; functions in your tests to ensure consistent handling regardless of Perl's internal encoding.</p> <h3>How do I convert a string to UTF-8?</h3>
<p>If you're mixing UTF-8 and non-UTF-8 strings, it is necessary to upgrade the non-UTF-8 strings to UTF-8. If you've got an SV, the easiest way to do this is:</p>

<pre>    sv_utf8_upgrade(sv);
</pre>
<p>However, you must not do this, for example:</p>

<pre>    if (!SvUTF8(left))
        sv_utf8_upgrade(left);
</pre>
<p>If you do this in a binary operator, you will actually change one of the strings that came into the operator, and, while it shouldn't be noticeable by the end user, it can cause problems in deficient code.</p>
<p>Instead, &quot;bytes_to_utf8&quot; will give you a UTF-8-encoded <b>copy</b> of its string argument. This is useful for having the data available for comparisons and so on, without harming the original SV. There's also &quot;utf8_to_bytes&quot; to go the other way, but naturally, this will fail if the string contains any characters above 255 that can't be represented in a single byte.</p> <h3>How do I compare strings?</h3>
<p>&quot;sv_cmp&quot; in perlapi and &quot;sv_cmp_flags&quot; in perlapi do a lexicographic comparison of two SVs, and handle UTF-8ness properly. Note, however, that Unicode specifies a much fancier mechanism for collation, available via the Unicode::Collate module.</p>
<p>To just compare two strings for equality/non-equality, you can just use memEQ() and memNE() as usual, except the strings must be both UTF-8 or not UTF-8 encoded.</p>
<p>To compare two strings case-insensitively, use foldEQ_utf8() (the strings don't have to have the same UTF-8ness).</p> <h3>Is there anything else I need to know?</h3>
<p>Not really. Just remember these things:</p>
<ul> <li>There's no way to tell if a &quot;char *&quot; or &quot;U8 *&quot; string is UTF-8 or not. But you can tell if an SV is to be treated as UTF-8 by calling &quot;DO_UTF8&quot; on it, after stringifying it with &quot;SvPV&quot; or a similar macro. And, you can tell if SV is actually UTF-8 (even if it is not to be treated as such) by looking at its &quot;SvUTF8&quot; flag (again after stringifying it). Don't forget to set the flag if something should be UTF-8. Treat the flag as part of the PV, even though it's not -- if you pass on the PV to somewhere, pass on the flag too.</li> <li>If a string is UTF-8, <b>always</b> use &quot;utf8_to_uvchr_buf&quot; to get at the value, unless UTF8_IS_INVARIANT(*s) in which case you can use *s.</li> <li>When writing a character UV to a UTF-8 string, <b>always</b> use &quot;uvchr_to_utf8&quot;, unless &quot;UVCHR_IS_INVARIANT(uv))&quot; in which case you can use &quot;*s = uv&quot;.</li> <li>Mixing UTF-8 and non-UTF-8 strings is tricky. Use &quot;bytes_to_utf8&quot; to get a new string which is UTF-8 encoded, and then combine them.</li>
</ul> <h2>Custom Operators</h2>
<p>Custom operator support is an experimental feature that allows you to define your own ops. This is primarily to allow the building of interpreters for other languages in the Perl core, but it also allows optimizations through the creation of &quot;macro-ops&quot; (ops which perform the functions of multiple ops which are usually executed together, such as &quot;gvsv, gvsv, add&quot;.)</p>
<p>This feature is implemented as a new op type, &quot;OP_CUSTOM&quot;. The Perl core does not &quot;know&quot; anything special about this op type, and so it will not be involved in any optimizations. This also means that you can define your custom ops to be any op structure -- unary, binary, list and so on -- you like.</p>
<p>It's important to know what custom operators won't do for you. They won't let you add new syntax to Perl, directly. They won't even let you add new keywords, directly. In fact, they won't change the way Perl compiles a program at all. You have to do those changes yourself, after Perl has compiled the program. You do this either by manipulating the op tree using a &quot;CHECK&quot; block and the &quot;B::Generate&quot; module, or by adding a custom peephole optimizer with the &quot;optimize&quot; module.</p>
<p>When you do this, you replace ordinary Perl ops with custom ops by creating ops with the type &quot;OP_CUSTOM&quot; and the &quot;op_ppaddr&quot; of your own PP function. This should be defined in XS code, and should look like the PP ops in &quot;pp_*.c&quot;. You are responsible for ensuring that your op takes the appropriate number of values from the stack, and you are responsible for adding stack marks if necessary.</p>
<p>You should also &quot;register&quot; your op with the Perl interpreter so that it can produce sensible error and warning messages. Since it is possible to have multiple custom ops within the one &quot;logical&quot; op type &quot;OP_CUSTOM&quot;, Perl uses the value of &quot;o-&gt;op_ppaddr&quot; to determine which custom op it is dealing with. You should create an &quot;XOP&quot; structure for each ppaddr you use, set the properties of the custom op with &quot;XopENTRY_set&quot;, and register the structure against the ppaddr using &quot;Perl_custom_op_register&quot;. A trivial example might look like:</p>

<pre>    static XOP my_xop;
    static OP *my_pp(pTHX);
    BOOT:
        XopENTRY_set(&amp;my_xop, xop_name, &quot;myxop&quot;);
        XopENTRY_set(&amp;my_xop, xop_desc, &quot;Useless custom op&quot;);
        Perl_custom_op_register(aTHX_ my_pp, &amp;my_xop);
</pre>
<p>The available fields in the structure are:</p>
<dl> 
<dt>xop_name</dt> 
<dd>A short name for your op. This will be included in some error messages, and will also be returned as &quot;$op-&gt;name&quot; by the B module, so it will appear in the output of module like B::Concise.</dd> 
<dt>xop_desc</dt> 
<dd>A short description of the function of the op.</dd> 
<dt>xop_class</dt> 
<dd>Which of the various *OP structures this op uses. This should be one of the &quot;OA_*&quot; constants from <i>op.h</i>, namely</dd>
</dl> <dl> 
<dt>OA_BASEOP</dt> 
 
<dt>OA_UNOP</dt> 
 
<dt>OA_BINOP</dt> 
 
<dt>OA_LOGOP</dt> 
 
<dt>OA_LISTOP</dt> 
 
<dt>OA_PMOP</dt> 
 
<dt>OA_SVOP</dt> 
 
<dt>OA_PADOP</dt> 
 
<dt>OA_PVOP_OR_SVOP</dt> 
<dd>This should be interpreted as '&quot;PVOP&quot;' only. The &quot;_OR_SVOP&quot; is because the only core &quot;PVOP&quot;, &quot;OP_TRANS&quot;, can sometimes be a &quot;SVOP&quot; instead.</dd> 
<dt>OA_LOOP</dt> 
 
<dt>OA_COP</dt> 

</dl> <p>The other &quot;OA_*&quot; constants should not be used.</p> <dl> 
<dt>xop_peep</dt> 
<dd>This member is of type &quot;Perl_cpeep_t&quot;, which expands to &quot;void (*Perl_cpeep_t)(aTHX_ OP *o, OP *oldop)&quot;. If it is set, this function will be called from &quot;Perl_rpeep&quot; when ops of this type are encountered by the peephole optimizer. <i>o</i> is the OP that needs optimizing; <i>oldop</i> is the previous OP optimized, whose &quot;op_next&quot; points to <i>o</i>.</dd> 
<dt>xop_dump</dt> 
<dd>This member is a pointer to a function of type &quot;void (pTHX_ OP *, struct OpDumpContext *)&quot;. If set, this function is called by op_dump() when dumping a custom operator of this type, after the op's basic fields have been printed. This function may make use of opdump_printf() to emit additional output that may be useful for debugging. <p>The opaque structure pointer passed in as its final argument should be passed directly into opdump_printf().</p> </dd>
</dl>
<p>&quot;B::Generate&quot; directly supports the creation of custom ops by name.</p> <h2>Stacks</h2>
<p>Descriptions above occasionally refer to &quot;the stack&quot;, but there are in fact many stack-like data structures within the perl interpreter. When otherwise unqualified, &quot;the stack&quot; usually refers to the value stack.</p>
<p>The various stacks have different purposes, and operate in slightly different ways. Their differences are noted below.</p> <h3>Value Stack</h3>
<p>This stack stores the values that regular perl code is operating on, usually intermediate values of expressions within a statement. The stack itself is formed of an array of SV pointers.</p>
<p>The base of this stack is pointed to by the interpreter variable &quot;PL_stack_base&quot;, of type &quot;SV **&quot;.</p>
<p>The head of the stack is &quot;PL_stack_sp&quot;, and points to the most recently-pushed item.</p>
<p>Items are pushed to the stack by using the PUSHs() macro or its variants described above; XPUSHs(), mPUSHs(), mXPUSHs() and the typed versions. Note carefully that the non-&quot;X&quot; versions of these macros do not check the size of the stack and assume it to be big enough. These must be paired with a suitable check of the stack's size, such as the &quot;EXTEND&quot; macro to ensure it is large enough. For example</p>

<pre>    EXTEND(SP, 4);
    mPUSHi(10);
    mPUSHi(20);
    mPUSHi(30);
    mPUSHi(40);
</pre>
<p>This is slightly more performant than making four separate checks in four separate mXPUSHi() calls.</p>
<p>As a further performance optimisation, the various &quot;PUSH&quot; macros all operate using a local variable &quot;SP&quot;, rather than the interpreter-global variable &quot;PL_stack_sp&quot;. This variable is declared by the &quot;dSP&quot; macro - though it is normally implied by XSUBs and similar so it is rare you have to consider it directly. Once declared, the &quot;PUSH&quot; macros will operate only on this local variable, so before invoking any other perl core functions you must use the &quot;PUTBACK&quot; macro to return the value from the local &quot;SP&quot; variable back to the interpreter variable. Similarly, after calling a perl core function which may have had reason to move the stack or push/pop values to it, you must use the &quot;SPAGAIN&quot; macro which refreshes the local &quot;SP&quot; value back from the interpreter one.</p>
<p>Items are popped from the stack by using the &quot;POPs&quot; macro or its typed versions, There is also a macro &quot;TOPs&quot; that inspects the topmost item without removing it.</p>
<p>Note specifically that SV pointers on the value stack do not contribute to the overall reference count of the xVs being referred to. If newly-created xVs are being pushed to the stack you must arrange for them to be destroyed at a suitable time; usually by using one of the &quot;mPUSH*&quot; macros or sv_2mortal() to mortalise the xV.</p> <h3>Mark Stack</h3>
<p>The value stack stores individual perl scalar values as temporaries between expressions. Some perl expressions operate on entire lists; for that purpose we need to know where on the stack each list begins. This is the purpose of the mark stack.</p>
<p>The mark stack stores integers as I32 values, which are the height of the value stack at the time before the list began; thus the mark itself actually points to the value stack entry one before the list. The list itself starts at &quot;mark + 1&quot;.</p>
<p>The base of this stack is pointed to by the interpreter variable &quot;PL_markstack&quot;, of type &quot;I32 *&quot;.</p>
<p>The head of the stack is &quot;PL_markstack_ptr&quot;, and points to the most recently-pushed item.</p>
<p>Items are pushed to the stack by using the PUSHMARK() macro. Even though the stack itself stores (value) stack indices as integers, the &quot;PUSHMARK&quot; macro should be given a stack pointer directly; it will calculate the index offset by comparing to the &quot;PL_stack_sp&quot; variable. Thus almost always the code to perform this is</p>

<pre>    PUSHMARK(SP);
</pre>
<p>Items are popped from the stack by the &quot;POPMARK&quot; macro. There is also a macro &quot;TOPMARK&quot; that inspects the topmost item without removing it. These macros return I32 index values directly. There is also the &quot;dMARK&quot; macro which declares a new SV double-pointer variable, called &quot;mark&quot;, which points at the marked stack slot; this is the usual macro that C code will use when operating on lists given on the stack.</p>
<p>As noted above, the &quot;mark&quot; variable itself will point at the most recently pushed value on the value stack before the list begins, and so the list itself starts at &quot;mark + 1&quot;. The values of the list may be iterated by code such as</p>

<pre>    for(SV **svp = mark + 1; svp &lt;= PL_stack_sp; svp++) {
      SV *item = *svp;
      ...
    }
</pre>
<p>Note specifically in the case that the list is already empty, &quot;mark&quot; will equal &quot;PL_stack_sp&quot;.</p>
<p>Because the &quot;mark&quot; variable is converted to a pointer on the value stack, extra care must be taken if &quot;EXTEND&quot; or any of the &quot;XPUSH&quot; macros are invoked within the function, because the stack may need to be moved to extend it and so the existing pointer will now be invalid. If this may be a problem, a possible solution is to track the mark offset as an integer and track the mark itself later on after the stack had been moved.</p>

<pre>    I32 markoff = POPMARK;
    ...
    SP **mark = PL_stack_base + markoff;
</pre> <h3>Temporaries Stack</h3>
<p>As noted above, xV references on the main value stack do not contribute to the reference count of an xV, and so another mechanism is used to track when temporary values which live on the stack must be released. This is the job of the temporaries stack.</p>
<p>The temporaries stack stores pointers to xVs whose reference counts will be decremented soon.</p>
<p>The base of this stack is pointed to by the interpreter variable &quot;PL_tmps_stack&quot;, of type &quot;SV **&quot;.</p>
<p>The head of the stack is indexed by &quot;PL_tmps_ix&quot;, an integer which stores the index in the array of the most recently-pushed item.</p>
<p>There is no public API to directly push items to the temporaries stack. Instead, the API function sv_2mortal() is used to mortalize an xV, adding its address to the temporaries stack.</p>
<p>Likewise, there is no public API to read values from the temporaries stack. Instead, the macros &quot;SAVETMPS&quot; and &quot;FREETMPS&quot; are used. The &quot;SAVETMPS&quot; macro establishes the base levels of the temporaries stack, by capturing the current value of &quot;PL_tmps_ix&quot; into &quot;PL_tmps_floor&quot; and saving the previous value to the save stack. Thereafter, whenever &quot;FREETMPS&quot; is invoked all of the temporaries that have been pushed since that level are reclaimed.</p>
<p>While it is common to see these two macros in pairs within an &quot;ENTER&quot;/ &quot;LEAVE&quot; pair, it is not necessary to match them. It is permitted to invoke &quot;FREETMPS&quot; multiple times since the most recent &quot;SAVETMPS&quot;; for example in a loop iterating over elements of a list. While you can invoke &quot;SAVETMPS&quot; multiple times within a scope pair, it is unlikely to be useful. Subsequent invocations will move the temporaries floor further up, thus effectively trapping the existing temporaries to only be released at the end of the scope.</p> <h3>Save Stack</h3>
<p>The save stack is used by perl to implement the &quot;local&quot; keyword and other similar behaviours; any cleanup operations that need to be performed when leaving the current scope. Items pushed to this stack generally capture the current value of some internal variable or state, which will be restored when the scope is unwound due to leaving, &quot;return&quot;, &quot;die&quot;, &quot;goto&quot; or other reasons.</p>
<p>Whereas other perl internal stacks store individual items all of the same type (usually SV pointers or integers), the items pushed to the save stack are formed of many different types, having multiple fields to them. For example, the &quot;SAVEt_INT&quot; type needs to store both the address of the &quot;int&quot; variable to restore, and the value to restore it to. This information could have been stored using fields of a &quot;struct&quot;, but would have to be large enough to store three pointers in the largest case, which would waste a lot of space in most of the smaller cases.</p>
<p>Instead, the stack stores information in a variable-length encoding of &quot;ANY&quot; structures. The final value pushed is stored in the &quot;UV&quot; field which encodes the kind of item held by the preceding items; the count and types of which will depend on what kind of item is being stored. The kind field is pushed last because that will be the first field to be popped when unwinding items from the stack.</p>
<p>The base of this stack is pointed to by the interpreter variable &quot;PL_savestack&quot;, of type &quot;ANY *&quot;.</p>
<p>The head of the stack is indexed by &quot;PL_savestack_ix&quot;, an integer which stores the index in the array at which the next item should be pushed. (Note that this is different to most other stacks, which reference the most recently-pushed item).</p>
<p>Items are pushed to the save stack by using the various &quot;SAVE...()&quot; macros. Many of these macros take a variable and store both its address and current value on the save stack, ensuring that value gets restored on scope exit.</p>

<pre>    SAVEI8(i8)
    SAVEI16(i16)
    SAVEI32(i32)
    SAVEINT(i)
    ...
</pre>
<p>There are also a variety of other special-purpose macros which save particular types or values of interest. &quot;SAVETMPS&quot; has already been mentioned above. Others include &quot;SAVEFREEPV&quot; which arranges for a PV (i.e. a string buffer) to be freed, or &quot;SAVEDESTRUCTOR&quot; which arranges for a given function pointer to be invoked on scope exit. A full list of such macros can be found in <i>scope.h</i>.</p>
<p>There is no public API for popping individual values or items from the save stack. Instead, via the scope stack, the &quot;ENTER&quot; and &quot;LEAVE&quot; pair forms a way to start and stop nested scopes. Leaving a nested scope via &quot;LEAVE&quot; will restore all of the saved values that had been pushed since the most recent &quot;ENTER&quot;.</p> <h3>Scope Stack</h3>
<p>As with the mark stack to the value stack, the scope stack forms a pair with the save stack. The scope stack stores the height of the save stack at which nested scopes begin, and allows the save stack to be unwound back to that point when the scope is left.</p>
<p>When perl is built with debugging enabled, there is a second part to this stack storing human-readable string names describing the type of stack context. Each push operation saves the name as well as the height of the save stack, and each pop operation checks the topmost name with what is expected, causing an assertion failure if the name does not match.</p>
<p>The base of this stack is pointed to by the interpreter variable &quot;PL_scopestack&quot;, of type &quot;I32 *&quot;. If enabled, the scope stack names are stored in a separate array pointed to by &quot;PL_scopestack_name&quot;, of type &quot;const char **&quot;.</p>
<p>The head of the stack is indexed by &quot;PL_scopestack_ix&quot;, an integer which stores the index of the array or arrays at which the next item should be pushed. (Note that this is different to most other stacks, which reference the most recently-pushed item).</p>
<p>Values are pushed to the scope stack using the &quot;ENTER&quot; macro, which begins a new nested scope. Any items pushed to the save stack are then restored at the next nested invocation of the &quot;LEAVE&quot; macro.</p> <h2>Dynamic Scope and the Context Stack</h2>
<p><b>Note:</b> this section describes a non-public internal API that is subject to change without notice.</p> <h3>Introduction to the context stack</h3>
<p>In Perl, dynamic scoping refers to the runtime nesting of things like subroutine calls, evals etc, as well as the entering and exiting of block scopes. For example, the restoring of a &quot;local&quot;ised variable is determined by the dynamic scope.</p>
<p>Perl tracks the dynamic scope by a data structure called the context stack, which is an array of &quot;PERL_CONTEXT&quot; structures, and which is itself a big union for all the types of context. Whenever a new scope is entered (such as a block, a &quot;for&quot; loop, or a subroutine call), a new context entry is pushed onto the stack. Similarly when leaving a block or returning from a subroutine call etc. a context is popped. Since the context stack represents the current dynamic scope, it can be searched. For example, &quot;next LABEL&quot; searches back through the stack looking for a loop context that matches the label; &quot;return&quot; pops contexts until it finds a sub or eval context or similar; &quot;caller&quot; examines sub contexts on the stack.</p>
<p>Each context entry is labelled with a context type, &quot;cx_type&quot;. Typical context types are &quot;CXt_SUB&quot;, &quot;CXt_EVAL&quot; etc., as well as &quot;CXt_BLOCK&quot; and &quot;CXt_NULL&quot; which represent a basic scope (as pushed by &quot;pp_enter&quot;) and a sort block. The type determines which part of the context union are valid.</p>
<p>The main division in the context struct is between a substitution scope (&quot;CXt_SUBST&quot;) and block scopes, which are everything else. The former is just used while executing &quot;s///e&quot;, and won't be discussed further here.</p>
<p>All the block scope types share a common base, which corresponds to &quot;CXt_BLOCK&quot;. This stores the old values of various scope-related variables like &quot;PL_curpm&quot;, as well as information about the current scope, such as &quot;gimme&quot;. On scope exit, the old variables are restored.</p>
<p>Particular block scope types store extra per-type information. For example, &quot;CXt_SUB&quot; stores the currently executing CV, while the various for loop types might hold the original loop variable SV. On scope exit, the per-type data is processed; for example the CV has its reference count decremented, and the original loop variable is restored.</p>
<p>The macro &quot;cxstack&quot; returns the base of the current context stack, while &quot;cxstack_ix&quot; is the index of the current frame within that stack.</p>
<p>In fact, the context stack is actually part of a stack-of-stacks system; whenever something unusual is done such as calling a &quot;DESTROY&quot; or tie handler, a new stack is pushed, then popped at the end.</p>
<p>Note that the API described here changed considerably in perl 5.24; prior to that, big macros like &quot;PUSHBLOCK&quot; and &quot;POPSUB&quot; were used; in 5.24 they were replaced by the inline static functions described below. In addition, the ordering and detail of how these macros/function work changed in many ways, often subtly. In particular they didn't handle saving the savestack and temps stack positions, and required additional &quot;ENTER&quot;, &quot;SAVETMPS&quot; and &quot;LEAVE&quot; compared to the new functions. The old-style macros will not be described further.</p> <h3>Pushing contexts</h3>
<p>For pushing a new context, the two basic functions are &quot;cx = cx_pushblock()&quot;, which pushes a new basic context block and returns its address, and a family of similar functions with names like cx_pushsub(cx) which populate the additional type-dependent fields in the &quot;cx&quot; struct. Note that &quot;CXt_NULL&quot; and &quot;CXt_BLOCK&quot; don't have their own push functions, as they don't store any data beyond that pushed by &quot;cx_pushblock&quot;.</p>
<p>The fields of the context struct and the arguments to the &quot;cx_*&quot; functions are subject to change between perl releases, representing whatever is convenient or efficient for that release.</p>
<p>A typical context stack pushing can be found in &quot;pp_entersub&quot;; the following shows a simplified and stripped-down example of a non-XS call, along with comments showing roughly what each function does.</p>

<pre> dMARK;
 U8 gimme      = GIMME_V;
 bool hasargs  = cBOOL(PL_op-&gt;op_flags &amp; OPf_STACKED);
 OP *retop     = PL_op-&gt;op_next;
 I32 old_ss_ix = PL_savestack_ix;
 CV *cv        = ....;
 /* ... make mortal copies of stack args which are PADTMPs here ... */
 /* ... do any additional savestack pushes here ... */
 /* Now push a new context entry of type 'CXt_SUB'; initially just
  * doing the actions common to all block types: */
 cx = cx_pushblock(CXt_SUB, gimme, MARK, old_ss_ix);
     /* this does (approximately):
         CXINC;              /* cxstack_ix++ (grow if necessary) */
         cx = CX_CUR();      /* and get the address of new frame */
         cx-&gt;cx_type        = CXt_SUB;
         cx-&gt;blk_gimme      = gimme;
         cx-&gt;blk_oldsp      = MARK - PL_stack_base;
         cx-&gt;blk_oldsaveix  = old_ss_ix;
         cx-&gt;blk_oldcop     = PL_curcop;
         cx-&gt;blk_oldmarksp  = PL_markstack_ptr - PL_markstack;
         cx-&gt;blk_oldscopesp = PL_scopestack_ix;
         cx-&gt;blk_oldpm      = PL_curpm;
         cx-&gt;blk_old_tmpsfloor = PL_tmps_floor;
         PL_tmps_floor        = PL_tmps_ix;
     */
 /* then update the new context frame with subroutine-specific info,
  * such as the CV about to be executed: */
 cx_pushsub(cx, cv, retop, hasargs);
     /* this does (approximately):
         cx-&gt;blk_sub.cv          = cv;
         cx-&gt;blk_sub.olddepth    = CvDEPTH(cv);
         cx-&gt;blk_sub.prevcomppad = PL_comppad;
         cx-&gt;cx_type            |= (hasargs) ? CXp_HASARGS : 0;
         cx-&gt;blk_sub.retop       = retop;
         SvREFCNT_inc_simple_void_NN(cv);
     */
</pre>
<p>Note that cx_pushblock() sets two new floors: for the args stack (to &quot;MARK&quot;) and the temps stack (to &quot;PL_tmps_ix&quot;). While executing at this scope level, every &quot;nextstate&quot; (amongst others) will reset the args and tmps stack levels to these floors. Note that since &quot;cx_pushblock&quot; uses the current value of &quot;PL_tmps_ix&quot; rather than it being passed as an arg, this dictates at what point &quot;cx_pushblock&quot; should be called. In particular, any new mortals which should be freed only on scope exit (rather than at the next &quot;nextstate&quot;) should be created first.</p>
<p>Most callers of &quot;cx_pushblock&quot; simply set the new args stack floor to the top of the previous stack frame, but for &quot;CXt_LOOP_LIST&quot; it stores the items being iterated over on the stack, and so sets &quot;blk_oldsp&quot; to the top of these items instead. Note that, contrary to its name, &quot;blk_oldsp&quot; doesn't always represent the value to restore &quot;PL_stack_sp&quot; to on scope exit.</p>
<p>Note the early capture of &quot;PL_savestack_ix&quot; to &quot;old_ss_ix&quot;, which is later passed as an arg to &quot;cx_pushblock&quot;. In the case of &quot;pp_entersub&quot;, this is because, although most values needing saving are stored in fields of the context struct, an extra value needs saving only when the debugger is running, and it doesn't make sense to bloat the struct for this rare case. So instead it is saved on the savestack. Since this value gets calculated and saved before the context is pushed, it is necessary to pass the old value of &quot;PL_savestack_ix&quot; to &quot;cx_pushblock&quot;, to ensure that the saved value gets freed during scope exit. For most users of &quot;cx_pushblock&quot;, where nothing needs pushing on the save stack, &quot;PL_savestack_ix&quot; is just passed directly as an arg to &quot;cx_pushblock&quot;.</p>
<p>Note that where possible, values should be saved in the context struct rather than on the save stack; it's much faster that way.</p>
<p>Normally &quot;cx_pushblock&quot; should be immediately followed by the appropriate &quot;cx_pushfoo&quot;, with nothing between them; this is because if code in-between could die (e.g. a warning upgraded to fatal), then the context stack unwinding code in &quot;dounwind&quot; would see (in the example above) a &quot;CXt_SUB&quot; context frame, but without all the subroutine-specific fields set, and crashes would soon ensue.</p>
<p>Where the two must be separate, initially set the type to &quot;CXt_NULL&quot; or &quot;CXt_BLOCK&quot;, and later change it to &quot;CXt_foo&quot; when doing the &quot;cx_pushfoo&quot;. This is exactly what &quot;pp_enteriter&quot; does, once it's determined which type of loop it's pushing.</p> <h3>Popping contexts</h3>
<p>Contexts are popped using cx_popsub() etc. and cx_popblock(). Note however, that unlike &quot;cx_pushblock&quot;, neither of these functions actually decrement the current context stack index; this is done separately using CX_POP().</p>
<p>There are two main ways that contexts are popped. During normal execution as scopes are exited, functions like &quot;pp_leave&quot;, &quot;pp_leaveloop&quot; and &quot;pp_leavesub&quot; process and pop just one context using &quot;cx_popfoo&quot; and &quot;cx_popblock&quot;. On the other hand, things like &quot;pp_return&quot; and &quot;next&quot; may have to pop back several scopes until a sub or loop context is found, and exceptions (such as &quot;die&quot;) need to pop back contexts until an eval context is found. Both of these are accomplished by dounwind(), which is capable of processing and popping all contexts above the target one.</p>
<p>Here is a typical example of context popping, as found in &quot;pp_leavesub&quot; (simplified slightly):</p>

<pre> U8 gimme;
 PERL_CONTEXT *cx;
 SV **oldsp;
 OP *retop;
 cx = CX_CUR();
 gimme = cx-&gt;blk_gimme;
 oldsp = PL_stack_base + cx-&gt;blk_oldsp; /* last arg of previous frame */
 if (gimme == G_VOID)
     PL_stack_sp = oldsp;
 else
     leave_adjust_stacks(oldsp, oldsp, gimme, 0);
 CX_LEAVE_SCOPE(cx);
 cx_popsub(cx);
 cx_popblock(cx);
 retop = cx-&gt;blk_sub.retop;
 CX_POP(cx);
 return retop;
</pre>
<p>The steps above are in a very specific order, designed to be the reverse order of when the context was pushed. The first thing to do is to copy and/or protect any return arguments and free any temps in the current scope. Scope exits like an rvalue sub normally return a mortal copy of their return args (as opposed to lvalue subs). It is important to make this copy before the save stack is popped or variables are restored, or bad things like the following can happen:</p>

<pre>    sub f { my $x =...; $x }  # $x freed before we get to copy it
    sub f { /(...)/;    $1 }  # PL_curpm restored before $1 copied
</pre>
<p>Although we wish to free any temps at the same time, we have to be careful not to free any temps which are keeping return args alive; nor to free the temps we have just created while mortal copying return args. Fortunately, leave_adjust_stacks() is capable of making mortal copies of return args, shifting args down the stack, and only processing those entries on the temps stack that are safe to do so.</p>
<p>In void context no args are returned, so it's more efficient to skip calling leave_adjust_stacks(). Also in void context, a &quot;nextstate&quot; op is likely to be imminently called which will do a &quot;FREETMPS&quot;, so there's no need to do that either.</p>
<p>The next step is to pop savestack entries: CX_LEAVE_SCOPE(cx) is just defined as LEAVE_SCOPE(cx-&gt;blk_oldsaveix). Note that during the popping, it's possible for perl to call destructors, call &quot;STORE&quot; to undo localisations of tied vars, and so on. Any of these can die or call exit(). In this case, dounwind() will be called, and the current context stack frame will be re-processed. Thus it is vital that all steps in popping a context are done in such a way to support reentrancy. The other alternative, of decrementing &quot;cxstack_ix&quot; <i>before</i> processing the frame, would lead to leaks and the like if something died halfway through, or overwriting of the current frame.</p>
<p>&quot;CX_LEAVE_SCOPE&quot; itself is safely re-entrant: if only half the savestack items have been popped before dying and getting trapped by eval, then the &quot;CX_LEAVE_SCOPE&quot;s in &quot;dounwind&quot; or &quot;pp_leaveeval&quot; will continue where the first one left off.</p>
<p>The next step is the type-specific context processing; in this case &quot;cx_popsub&quot;. In part, this looks like:</p>

<pre>    cv = cx-&gt;blk_sub.cv;
    CvDEPTH(cv) = cx-&gt;blk_sub.olddepth;
    cx-&gt;blk_sub.cv = NULL;
    SvREFCNT_dec(cv);
</pre>
<p>where it's processing the just-executed CV. Note that before it decrements the CV's reference count, it nulls the &quot;blk_sub.cv&quot;. This means that if it re-enters, the CV won't be freed twice. It also means that you can't rely on such type-specific fields having useful values after the return from &quot;cx_popfoo&quot;.</p>
<p>Next, &quot;cx_popblock&quot; restores all the various interpreter vars to their previous values or previous high water marks; it expands to:</p>

<pre>    PL_markstack_ptr = PL_markstack + cx-&gt;blk_oldmarksp;
    PL_scopestack_ix = cx-&gt;blk_oldscopesp;
    PL_curpm         = cx-&gt;blk_oldpm;
    PL_curcop        = cx-&gt;blk_oldcop;
    PL_tmps_floor    = cx-&gt;blk_old_tmpsfloor;
</pre>
<p>Note that it <i>doesn't</i> restore &quot;PL_stack_sp&quot;; as mentioned earlier, which value to restore it to depends on the context type (specifically &quot;for (list) {}&quot;), and what args (if any) it returns; and that will already have been sorted out earlier by leave_adjust_stacks().</p>
<p>Finally, the context stack pointer is actually decremented by CX_POP(cx). After this point, it's possible that the current context frame could be overwritten by other contexts being pushed. Although things like ties and &quot;DESTROY&quot; are supposed to work within a new context stack, it's best not to assume this. Indeed on debugging builds, CX_POP(cx) deliberately sets &quot;cx&quot; to null to detect code that is still relying on the field values in that context frame. Note in the pp_leavesub() example above, we grab &quot;blk_sub.retop&quot; <i>before</i> calling &quot;CX_POP&quot;.</p> <h3>Redoing contexts</h3>
<p>Finally, there is cx_topblock(cx), which acts like a super-&quot;nextstate&quot; as regards to resetting various vars to their base values. It is used in places like &quot;pp_next&quot;, &quot;pp_redo&quot; and &quot;pp_goto&quot; where rather than exiting a scope, we want to re-initialise the scope. As well as resetting &quot;PL_stack_sp&quot; like &quot;nextstate&quot;, it also resets &quot;PL_markstack_ptr&quot;, &quot;PL_scopestack_ix&quot; and &quot;PL_curpm&quot;. Note that it doesn't do a &quot;FREETMPS&quot;.</p> <h2>Reference-counted argument stack</h2> <h3>Introduction</h3>
<p>As of perl 5.40, there is a build option, &quot;PERL_RC_STACK&quot;, not enabled by default, which requires that items pushed onto, or popped off the argument stack have their reference counts adjusted. It is intended that eventually this will be the default way (and finally the only way) to configure perl.</p>
<p>The macros which manipulate the stack such as <b>PUSHs()</b> and <b>POPs()</b> don't adjust the reference count of the SV. Most of the time this is fine, since something else is keeping the SV alive while on the argument stack, such a pointer from the TEMPs stack, or from the pad (e.g. a lexical variable or a &quot;PADTMP&quot;). Occasionally this can go horribly wrong. For example, this code:</p>

<pre>    my @a = (1,2,3);
    sub f { @a = (); print &quot;(@_)\n&quot; };
    f(@a, 4);
</pre>
<p>may print undefined or random freed values, since some of the elements of @_, which have been aliased to the elements of @a, have been freed. &quot;PERL_RC_STACK&quot; is intended to fix this by making each SV pointer on the argument stack increment the reference count (RC) of the SV by one.</p>
<p>In this new environment, unmodified existing PP and XS functions, which have been written assuming a non reference-counted stack (non-RC for short), are called via special wrapper functions which adjust the stack before and after. At the moment there is no API to write an RC XS function, so all XS code will continue to be called via a wrapper (which makes them slightly slower), but means that in general, CPAN distributions containing XS code continue to work without modification.</p>
<p>However, PP functions, either in perl core, or those in XS functions used to implement custom ops or to override the PP functions for built-in ops, need dealing with specially. For the latter, they can just be wrapped; this involves the least work, but has a performance impact. In the longer term, and for core PP functions, they need unwrapping and rewriting using a new API. With this, the old macros such as <b>PUSHs()</b> have been replaced with a new set of (mostly inline) functions with a common prefix, such as <b>rpp_push_1()</b>. &quot;RPP&quot; stands for &quot;reference-counted push and pop functions&quot;. The new functions modify the reference count on &quot;PERL_RC_STACK&quot; builds, while leaving them unadjusted otherwise. Thus in core they generally work in both cases, while in XS code they are portable to older perl versions via &quot;PPPort&quot; (XXX assuming that they get been added to &quot;PPPort&quot;).</p>
<p>The rest of this section is mainly concerned with how to convert existing PP functions, and how to write new PP functions to use the new &quot;rpp_&quot; API.</p>
<p>A reference-counted perl can be built using the PERL_RC_STACK define. For development and debugging purposes, it is best to enable leaking scalar debugging too, as that displays extra information about scalars that have leaked or been prematurely freed.</p>

<pre>    Configure -DDEBUGGING \
      -Accflags='-DPERL_RC_STACK -DDEBUG_LEAKING_SCALARS'
</pre> <h3>Reference counted stack states</h3>
<p>In the new regime, the current argument stack can be in one of three states, which can be determined by the shown expression.</p>
<ul> <li>not reference-counted  <pre>    !AvREAL(PL_curstack)
    </pre> <p>In this case, perl will assume when emptying the stack (such as during a <b>croak()</b>) that the items on it don't need freeing. This is the traditional perl behaviour. On &quot;PERL_RC_STACK&quot; builds, such stacks will be rarely encountered.</p> </li> <li>fully reference-counted  <pre>    AvREAL(PL_curstack) &amp;&amp; !PL_curstackinfo-&gt;si_stack_nonrc_base
    </pre> <p>All the items on the stack are reference counted, and will be freed by functions like <b>rpp_popfree_1()</b> or if perl <b>croak()</b>s. This is the normal state of the stack in &quot;PERL_RC_STACK&quot; builds.</p> </li> <li>partially reference-counted (split)  <pre>    AvREAL(PL_curstack) &amp;&amp; PL_curstackinfo-&gt;si_stack_nonrc_base &gt; 0
    </pre> <p>In this case, items on the stack from the index &quot;si_stack_nonrc_base&quot; upwards are non-RC; those below are RC. This state occurs when a PP or XS function has been wrapped. In this case, the wrapper function pushes a non-RC copy of the arg pointers above the cut then calls the real function. When that returns, the wrapper function bumps up the RC of any returned args. See below for more details.</p> </li>
</ul>
<p>Note that perl uses a stack-of-stacks, and the <b>AvREAL()</b> and &quot;si_stack_nonrc_base&quot; states are per stack. When perl starts up, the main stack is RC, but by default, new stacks pushed in XS code via <b>PUSHSTACKi()</b> are non-RC, so it is quite possible to get a mixture. The perl core itself uses the new <b>push_stackinfo()</b> function which replaces <b>PUSHSTACKi()</b> and allows you to specify that the new stack should be RC by default. (XXX core mostly hasn't actually been updated yet to use <b>push_stackinfo()</b>)</p>
<p>Most places in the core assume a particular RC environment. In particular, it is assumed that within a runops loop, all the PP functions are RC-aware, either because they have been (re)written to be aware, or because they have been wrapped. Whenever a runops loop is entered via <b>CALLRUNOPS()</b>, it will check the current state of the stack, and if it's not fully RC, will temporarily update its contents to be fully RC before entering the main runops loop. Then if necessary it will restore the stack to its old state on return. This means that functions like <b>call_sv()</b>, which can be called from any environment (e.g. RC core or wrapped and temporarily non-RC XS code) will always do the Right Thing when invoking the runops loop, no matter what the current stack state is.</p>
<p>Similarly, croaks and the like (which can occur anywhere) have to be able to handle both stack types. So there are a few places in core - <b>call_sv()</b>, <b>eval_sv()</b> etc, <b>Perl_die_unwind()</b> and <b>S_my_exit_jump()</b> - which have been specially crafted to handle both cases; everything else can assume a fixed environment.</p> <h3>Wrapping</h3>
<p>Normally a core PP function is declared like this:</p>

<pre>    PP(pp_foo)
    {
        ...
    }
</pre>
<p>This expands to something like:</p>

<pre>    OP* Perl_pp_foo(pTHX)
    {
        ...
    }
</pre>
<p>When such a function needs to be wrapped, it is instead declared as:</p>

<pre>    PP_wrapped(pp_foo, nargs, nlists)
    {
        ...
    }
</pre>
<p>which on non-RC builds, expands to the same as <b>PP()</b> (the extra args are ignored). On RC builds it expands to something like</p>

<pre>    OP* Perl_pp_foo(pTHX)
    {
        return Perl_pp_wrap(aTHX_ S_Perl_pp_foo_norc, nargs, nlists);
    }
    STATIC OP* S_Perl_pp_foo_norc(pTHX)
    {
        ...
    }
</pre>
<p>Here the externally visible PP function calls <b>pp_wrap()</b>, which adjusts the stack contents, then calls the hidden real body of the PP function, then on return, adjusts the stack back.</p>
<p>There is an API macro, <b>XSPP_wrapped()</b>, intended for use on PP functions declared in XS code, It is identical to <b>PP_wrapped()</b>, except that it doesn't prepend a &quot;Perl_&quot; prefix to the function name.</p>
<p>The &quot;nargs&quot; and &quot;nlists&quot; parameters to the macro are numeric constants or simple expressions which specify how many arguments the PP function expects, or how many lists it expects. For example,</p>

<pre>    PP_wrapped(pp_add, 2, 0);     /* consumes two args off the stack */
    PP_wrapped(pp_readline,       /* consumes one or two args */
            ((PL_op-&gt;op_flags &amp; OPf_STACKED) ? 2 : 1), 0);
    PP_wrapped(pp_push, 0, 1);    /* consumes one list */
    PP_wrapped(pp_aassign, 0, 2); /* consumes two lists */
</pre>
<p>To understand what <b>pp_wrap()</b> does, consider calling <b>Perl_pp_foo()</b> which expects three arguments. On entry the stack may look like:</p>

<pre>    ... A+ B+ C+
</pre>
<p>(where the &quot;+&quot; indicates that the pointers to A, B and C are each reference counted). The wrapper function <b>pp_wrap()</b> marks a cut at the current stack position using &quot;si_stack_nonrc_base&quot;, then, based on the value of &quot;nargs&quot;, pushes a copy of those three pointers above the cut:</p>

<pre>    ... A+ B+ C+ | A0 B0 C0
</pre>
<p>(where the 0 indicates that the pointers aren't RC), then calls the real PP function, <b>S_Perl_pp_foo_norc()</b>. That function processes A, B and C, pops them off the stack, and pushes some result SVs. None of this manipulation adjusts any RCs. On return to <b>pp_wrap()</b>, the stack may look something like:</p>

<pre>    ... A+ B+ C+ | X0 Y0
</pre>
<p>The wrapper function bumps up the RCs of X and Y, decrements A B C, shifts the results down and sets &quot;si_stack_nonrc_base&quot; to zero, leaving the stack as:</p>

<pre>    ... X+ Y+
</pre>
<p>In places like <b>pp_entersub()</b>, a similar wrapping (via the functions <b>rpp_invoke_xs()</b> and then <b>xs_wrap()</b>) is done when calling XS subs.</p>
<p>When &quot;nlists&quot; is positive, a similar action takes place, except that the mark stack is examined (and adjusted) in order to determine the number of args that need copying.</p>
<p>A complex calling environment might have multiple nested stacks with different RC states. Perl starts off with an RC stack. Then for example, <b>pp_entersub()</b> is called, which (via <b>xs_wrap()</b>) splits the stack and executes the XS function in a non-RC environment. That function may call <b>PUSHSTACKi()</b>, which creates a new non-RC stack, then calls <b>call_sv()</b>, which does <b>CALLRUNOPS()</b>, which causes the new stack to temporarily become RC. Then a tied method is called, which pushes a new RC stack, and so on. (XXX currently tied methods actually push a non-RC stack. To be fixed soon).</p> <h3>(Re)writing a PP function using the <b>rpp_()</b> API</h3>
<p>Wrapping a PP function has a performance overhead, and is there mainly as a temporary crutch. Eventually, PP functions should be updated to use <b>rpp_()</b> functions, and any new PP functions should be written this way from scratch and thus not ever need wrapping.</p>
<p>A couple examples of core PP functions being converted can be seen in the commits &quot;v5.39.1-304-g205fcd8410&quot; and &quot;v5.39.1-303-g2fe263a83a&quot;, which demonstrate a unary and a binary op being converted (<b>pp_not()</b> and <b>pp_and()</b>).</p>
<p>The traditional PP stack API consisted of a &quot;dSP&quot; declaration, plus a number of macros to push, pop and extend the stack. A <i>very simplified</i> <b>pp_add()</b> function might look something like:</p>

<pre>    PP(pp_add)
    {
        dSP;
        dTARGET;
        IV right = SvIV(POPs);
        IV left  = SvIV(POPs);
        TARGi(left + right, 1);
        PUSHs(TARG);
        PUTBACK;
        return NORMAL;
    }
</pre>
<p>which expands to something like:</p>

<pre>    {
        SV **sp = PL_stack_sp;
        SV *targ = PAD_SV(PL_op-&gt;op_targ);
        IV right = SvIV(*sp--);
        IV left  = SvIV(*sp--);
        sv_setiv(targ, left + right);
        *++sp = targ;
        PL_stack_sp = sp;
        return PL_op-&gt;op_next;
    }
</pre>
<p>The whole &quot;dSP&quot; thing harks back to the days before decent optimising compilers. It was always error-prone, e.g. if you forgot a &quot;PUTBACK&quot; or &quot;SPAGAIN&quot;. The new API always just accesses &quot;PL_stack_sp&quot; directly. In fact the first step of upgrading a PP function is always to remove the &quot;dSP&quot; declaration. This has the happy side effect that any old-style macros left in the pp function which implicitly use &quot;sp&quot; will become compile errors. The existence of a &quot;dSP&quot; somewhere in core is a good sign that that function still needs updating.</p>
<p>An obvious question is: why not just modify the definitions of the <b>PUSHs()</b> etc macros to modify reference counts on RC builds? The basic problem is that an SV may now be kept alive only by a single reference count from the stack (formerly, they tended to be on the TEMPs stack too). So in code like:</p>

<pre>    SV *sv = POPs;
    IV i = SvIV(sv);
</pre>
<p>including an <b>SvREFCNT_dec()</b> in the &quot;POPs&quot; macro definition would cause &quot;sv&quot; to be freed immediately, before its integer value can be read.</p>
<p>A potential issue with the new regime is that perl can croak at basically any point in execution (e.g. the <b>SvIV()</b> above might call <b>FETCH()</b> on a tied variable which then croaks). Thus at all times, the RC of each SV must be properly accounted for. In the example above, a naive approach to avoiding a premature free of &quot;sv&quot; might be:</p>

<pre>    SV *sv = *PL_stack_sp--;
    IV i = SvIV(sv);
    SvREFCNT_dec(sv); // got i, so ok to free sv now
</pre>
<p>but that means that &quot;sv&quot; leaks if <b>SvIV()</b> triggers a croak.</p>
<p>To avoid that, the new regime has the general outline that arguments are left on the stack <i>until they are finished with</i>, then removed and their reference count adjusted at that point. With the new API, the <b>pp_add()</b> function looks something like:</p>

<pre>    {
        dTARGET;
        IV right = SvIV(PL_stack_sp[ 0]); // NB: arguments left on stack
        IV left  = SvIV(PL_stack_sp[-1]);
        TARGi(left + right, 1);
        rpp_replace_2_1(targ);
        return NORMAL;
    }
</pre>
<p>The <b>rpp_replace_2_1()</b> function pops two values off the stack and pushes one new value on, while adjusting reference counts as appropriate (depending on whether built with &quot;PERL_RC_STACK&quot; or not).</p>
<p>The <b>rpp_()</b> functions in the new API will be described in detail below, but in summary:</p>

<pre> new function            approximate old equivant
 ------------            -----------------------
 rpp_extend(n)           EXTEND(SP, n)
 rpp_push_1(sv)          PUSHs(sv)
 rpp_push_2(sv1, sv2))   PUSHs(sv1); PUSHs(sv2)
 rpp_xpush_1(sv)         XPUSHs(sv)
 rpp_xpush_2(sv1, sv2))  EXTEND(SP,2); PUSHs(sv1); PUSHs(sv2);
 rpp_push_1_norc(sv)     mPUSHs(sv)     // on RC builds, skips RC++;
                                        // on non-RC builds, mortalises
 rpp_popfree_1()         (void)POPs;
 rpp_popfree_2()         (void)POPs; (void)POPs;
 rpp_popfree_to(svp)     PL_stack_sp = svp;
 rpp_obliterate_stack_to(ix)           // see description below
 sv = rpp_pop_1_norc()   sv = SvREFCNT_inc(POPs)
 rpp_replace_1_1(sv)     (void)POPs; PUSHs(sv);
 rpp_replace_2_1(sv)     (void)POPs; (void)POPs; PUSHs(sv);
 rpp_replace_at(sp, sv)  *sp = sv;
 rpp_replace_at_norc(sp, sv) *sp = sv_2mortal(sv);
 rpp_context(mark, gimme,
             extra)      SP -= extra;
                         // impose void/scalar/list context on return args
                         SP = (gimme == G_VOID) ? mark : ....
 rpp_try_AMAGIC_1()      tryAMAGICun_MG()
 rpp_try_AMAGIC_2()      tryAMAGICbin_MG()
 rpp_is_lone(sv)         SvTEMP(sv) &amp;&amp; SvREFCNT(sv) == 1
 rpp_stack_is_rc()       no equivalent
 rpp_invoke_xs(cv)       CvXSUB(cv)(aTHX_ cv);
 (no replacement)        dATARGET   // just write the macro body in full
</pre>
<p>There are also some &quot;_NN&quot; variants which assume that any items being removed from the stack are non-NULL, and so are slightly more efficient:</p>

<pre> rpp_popfree_1_NN()
 rpp_popfree_2_NN()
 rpp_popfree_to_NN(svp)
 rpp_replace_1_1_NN(sv)
 rpp_replace_2_1_NN(sv)
 rpp_replace_at_NN(sp, sv)
 rpp_replace_at_norc_NN(sp, sv)
</pre>
<p>There are also a few &quot;_IMM&quot; variants, which expect the single pushed or replacement value to be an immortal, such as &amp;PL_sv_undef - this skips incrementing the ref count of the immortal SV. It doesn't matter if the ref count of the SV prematurely reaches zero, as <b>sv_free2()</b> will just resurrect it. Not every variant is provided; if a suitable one doesn't exist, just using a standard &quot;_1&quot; version is fine, albeit slightly slower.</p>

<pre> rpp_push_IMM(&amp;PL_sv_undef)
 rpp_xpush_IMM(&amp;PL_sv_zero)
 rpp_replace_1_IMM_NN(&amp;PL_sv_yes)
 rpp_replace_2_IMM_NN(&amp;PL_sv_no)
</pre>
<p>Other new C and perl functions related to reference-counted stacks are:</p>

<pre> push_stackinfo(type,rc) PUSHSTACKi(type)
 pop_stackinfo()         POPSTACK()
 switch_argstack(to)     SWITCHSTACK(from,to)
 (Internals::stack_refcounted() &amp; 1) # perl built with PERL_RC_STACK
</pre>
<p>Some of these new functions are trivial, but should be used in preference to writing direct code because they will work on both RC and non-RC builds, and may do extra checks and assertions on &quot;DEBUGGING&quot; builds.</p>
<p>Note that <b>rpp_popfree_1()</b> etc aren't direct replacements for &quot;POPs&quot;. The <b>rpp_()</b> variants don't return a value and are intended to be called when the SV is finished with. So</p>

<pre>    SV *sv = POPs;
    ... do stuff with sv ...
</pre>
<p>becomes</p>

<pre>    SV *sv = *PL_stack_sp;
    ... do stuff with sv ...
    rpp_popfree_1(); /* does SvREFCNT_dec(*PL_stack_sp--) */
</pre>
<p>The <b>rpp_replace_M_N()</b> functions are shortcuts for popping and freeing &quot;M&quot; items then pushing and bumping up the RCs of &quot;N&quot; items. Note that they handle edge cases such as an old and new SV being the same.</p>
<p>rpp_replace_at(sp, sv) is similar to <b>rpp_replace_1_1()</b>, except that it replaces an SV at an address in the stack rather than at the top.</p>
<p>rpp_replace_at_norc(sp, sv) is similar to <b>rpp_replace_at()</b>, except that it assumes that &quot;sv&quot; already has a bumped reference count. So, a bit like <b>rpp_push_1_norc()</b> (see below), it doesn't bother increasing &quot;sv&quot;'s reference count, or on non-RC builds it mortalises it instead.</p>
<p>rpp_popfree_to(svp) is designed to replace code like</p>

<pre>    PL_stack_sp = PL_stack_base + cx-&gt;blk_oldsp;
</pre>
<p>which typically appears in list ops or scope exits when the arguments are finished with. Left unaltered, all the SVs above &quot;oldsp&quot; would leak. The new approach is</p>

<pre>    rpp_popfree_to(PL_stack_base + cx-&gt;blk_oldsp);
</pre>
<p>There is a rarely-used variant of this, <b>rpp_obliterate_stack_to()</b>, which pops the stack back to the specified index regardless of the current RC state of the stack. So for example if the stack is split, it will only adjust the RCs of any SVs which are below the split point, while <b>rpp_popfree_to()</b> would mindlessly free <i>all</i> SVs (on RC builds anyway). For normal PP functions you should only ever use <b>rpp_popfree_to()</b>, which is faster.</p>
<p>There are no new equivalents for all the convenience macros like <b>POPi()</b> and (shudder) <b>dPOPPOPiirl()</b>. These should be replaced with the <b>rpp_()</b> functions above and with the conversions and variable declarations being made explicit, e.g. <b>dPOPPOPiirl()</b> becomes:</p>

<pre>    IV right = SvIV(PL_stack_sp[ 0]);
    IV left  = SvIV(PL_stack_sp[-1]);
    rpp_popfree_2();
</pre>
<p>A couple of the <b>rpp_()</b> functions with &quot;norc&quot; in their names don't adjust the reference count on RC builds (but, conversely, do on non-RC builds).</p>
<p>rpp_push_1_norc(sv) does a simple &quot;*++PL_stack_sp = sv&quot; on RC builds. It is typically used to &quot;root&quot; a newly-created SV, which already has an RC of 1. On non-RC builds it mortalises the SV instead. So for example, code which used to look like</p>

<pre>    mPUSHs(newSViv(i));
</pre>
<p>and which expanded to the equivalent of:</p>

<pre>    PUSHs(sv_2mortal(newSViv(i));
</pre>
<p>should be rewritten as:</p>

<pre>    rpp_push_1_norc(newSViv(i));
</pre>
<p>This is because <b>newSViv()</b> and similar create a new SV with a reference count one too high (1 rather than 0). This count is then &quot;donated&quot; to the stack by pushing it. Conversely on non-RC builds, the count is donated to the TEMPs stack.</p>
<p>Similarly, on RC builds, &quot;sv = rpp_pop_1_norc()&quot; does a simple &quot;sv = *PL_stack_sv--&quot; without adjusting the reference count, while on non-RC builds it actually increments the SV's reference count. It is intended for cases where you immediately want to increment the reference count again after popping, e.g. where the SV is to be immediately embedded somewhere. For example this code:</p>

<pre>    SV *sv = PL_stack_sp[0];
    SvREFCNT_inc(sv);
    av_store(av, i, sv); /* in real life should check return value */
    rpp_popfree_1();
</pre>
<p>can be more efficiently written as</p>

<pre>    av_store(av, i, rpp_pop_1_norc());
</pre>
<p>By using this function, the code works correctly on both RC and non-RC builds.</p>
<p>A common operation on list ops is to impose void, scalar or list context on the return arguments, possibly discarding all, or all except one, of them. rpp_context(mark, gimme, extra) does this. As a first step (for convenience and efficiency) it notionally pops &quot;extra&quot; args off the stack. Then for list context, leaves things as is. For void context, the stack pointer is reset to mark, and everything above is popped. For scalar, the top argument (or &amp;PL_sv_undef) is moved from the top to mark+1 and everything above is discarded.</p>
<p>The macros which appear at the start of many PP functions to check for unary or binary op overloading (among other things) have been replaced with <b>rpp_try_AMAGIC_1()</b> and <b>_2()</b> inline functions, which now rely on the calling PP function to choose whether to return immediately rather than the return being hidden away in the macro.</p>
<p>The <b>rpp_invoke_xs()</b> function calls the XS function associated with the CV, but may do so via a wrapper function to adjust the stack as necessary.</p>
<p>In the spirit of hiding away less in macros, &quot;dATARGET&quot; hasn't been given a replacement; where its effect is needed, it is now written out in full; see <b>pp_add()</b> for an example.</p>
<p>Finally, a couple of <b>rpp()</b> functions provide information rather than manipulate the stack.</p>
<p>rpp_is_lone(sv) indicates whether &quot;sv&quot;, assumed to be still on the stack, it kept alive only by a single reference-counted pointer from the argument and/or temps stacks, and thus is a candidate for some optimisations (like skipping the copying of return arguments from a subroutine call).</p>
<p><b>rpp_stack_is_rc()</b> indicates whether the current stack is currently reference-counted. It's used mainly in a few places like <b>call_sv()</b> which can be called from anywhere, and thus have to deal with both cases.</p>
<p>So for example, rather than using <b>rpp_xpush_1()</b>, <b>call_sv()</b> has lines like:</p>

<pre>        rpp_extend(1);
        *++PL_stack_sp = sv;
    #ifdef PERL_RC_STACK
        if (rpp_stack_is_rc())
            SvREFCNT_inc_simple_void_NN(sv);
    #endif
</pre>
<p>which works on both standard builds and RC builds, and works whether <b>call_sv()</b> is called from a standard PP function (<b>rpp_stack_is_rc()</b> is true) or from a wrapped PP or XS function (<b>rpp_stack_is_rc()</b> is false). Note that you're unlikely to need to use this function, as in most places, such as PP or XS functions, it is always RC or non-RC respectively. In fact on debugging builds under &quot;PERL_RC_STACK&quot;, <b>PUSHs()</b> and similar macros include an &quot;assert(!rpp_stack_is_rc())&quot;, while <b>rpp_push_1()</b> and similar functions have &quot;assert(rpp_stack_is_rc())&quot;.</p>
<p>The macros for pushing new stackinfos have been replaced with inline functions which don't rely on &quot;dSP&quot; being in scope, and which have less ambiguous names: they make it clear that a new <i>stackinfo</i> is being pushed, rather than just some sort of <i>stack</i>. <b>push_stackinfo()</b> also has a boolean argument indicating whether the new argument stack should be reference-counted or not. For backwards compatibility, PUSHSTACKi(type) is defined to be push_stackinfo(type, 0).</p>
<p>Some test scripts check for things like leaks by testing that the reference count of a particular variable has an expected value. If this is different on a perl built with &quot;PERL_RC_STACK&quot;, then the perl function <b>Internals::stack_refcounted()</b> can be used. This returns an integer, the lowest bit of which indicates that perl was built with &quot;PERL_RC_STACK&quot;. Other bits are reserved for future use and should be masked out.</p> <h2>Slab-based operator allocation</h2>
<p><b>Note:</b> this section describes a non-public internal API that is subject to change without notice.</p>
<p>Perl's internal error-handling mechanisms implement &quot;die&quot; (and its internal equivalents) using longjmp. If this occurs during lexing, parsing or compilation, we must ensure that any ops allocated as part of the compilation process are freed. (Older Perl versions did not adequately handle this situation: when failing a parse, they would leak ops that were stored in C &quot;auto&quot; variables and not linked anywhere else.)</p>
<p>To handle this situation, Perl uses <i>op slabs</i> that are attached to the currently-compiling CV. A slab is a chunk of allocated memory. New ops are allocated as regions of the slab. If the slab fills up, a new one is created (and linked from the previous one). When an error occurs and the CV is freed, any ops remaining are freed.</p>
<p>Each op is preceded by two pointers: one points to the next op in the slab, and the other points to the slab that owns it. The next-op pointer is needed so that Perl can iterate over a slab and free all its ops. (Op structures are of different sizes, so the slab's ops can't merely be treated as a dense array.) The slab pointer is needed for accessing a reference count on the slab: when the last op on a slab is freed, the slab itself is freed.</p>
<p>The slab allocator puts the ops at the end of the slab first. This will tend to allocate the leaves of the op tree first, and the layout will therefore hopefully be cache-friendly. In addition, this means that there's no need to store the size of the slab (see below on why slabs vary in size), because Perl can follow pointers to find the last op.</p>
<p>It might seem possible to eliminate slab reference counts altogether, by having all ops implicitly attached to &quot;PL_compcv&quot; when allocated and freed when the CV is freed. That would also allow &quot;op_free&quot; to skip &quot;FreeOp&quot; altogether, and thus free ops faster. But that doesn't work in those cases where ops need to survive beyond their CVs, such as re-evals.</p>
<p>The CV also has to have a reference count on the slab. Sometimes the first op created is immediately freed. If the reference count of the slab reaches 0, then it will be freed with the CV still pointing to it.</p>
<p>CVs use the &quot;CVf_SLABBED&quot; flag to indicate that the CV has a reference count on the slab. When this flag is set, the slab is accessible via &quot;CvSTART&quot; when &quot;CvROOT&quot; is not set, or by subtracting two pointers &quot;(2*sizeof(I32 *))&quot; from &quot;CvROOT&quot; when it is set. The alternative to this approach of sneaking the slab into &quot;CvSTART&quot; during compilation would be to enlarge the &quot;xpvcv&quot; struct by another pointer. But that would make all CVs larger, even though slab-based op freeing is typically of benefit only for programs that make significant use of string eval.</p>
<p>When the &quot;CVf_SLABBED&quot; flag is set, the CV takes responsibility for freeing the slab. If &quot;CvROOT&quot; is not set when the CV is freed or undeffed, it is assumed that a compilation error has occurred, so the op slab is traversed and all the ops are freed.</p>
<p>Under normal circumstances, the CV forgets about its slab (decrementing the reference count) when the root is attached. So the slab reference counting that happens when ops are freed takes care of freeing the slab. In some cases, the CV is told to forget about the slab (&quot;cv_forget_slab&quot;) precisely so that the ops can survive after the CV is done away with.</p>
<p>Forgetting the slab when the root is attached is not strictly necessary, but avoids potential problems with &quot;CvROOT&quot; being written over. There is code all over the place, both in core and on CPAN, that does things with &quot;CvROOT&quot;, so forgetting the slab makes things more robust and avoids potential problems.</p>
<p>Since the CV takes ownership of its slab when flagged, that flag is never copied when a CV is cloned, as one CV could free a slab that another CV still points to, since forced freeing of ops ignores the reference count (but asserts that it looks right).</p>
<p>To avoid slab fragmentation, freed ops are marked as freed and attached to the slab's freed chain (an idea stolen from DBM::Deep). Those freed ops are reused when possible. Not reusing freed ops would be simpler, but it would result in significantly higher memory usage for programs with large &quot;if (DEBUG) {...}&quot; blocks.</p>
<p>&quot;SAVEFREEOP&quot; is slightly problematic under this scheme. Sometimes it can cause an op to be freed after its CV. If the CV has forcibly freed the ops on its slab and the slab itself, then we will be fiddling with a freed slab. Making &quot;SAVEFREEOP&quot; a no-op doesn't help, as sometimes an op can be savefreed when there is no compilation error, so the op would never be freed. It holds a reference count on the slab, so the whole slab would leak. So &quot;SAVEFREEOP&quot; now sets a special flag on the op (&quot;-&gt;op_savefree&quot;). The forced freeing of ops after a compilation error won't free any ops thus marked.</p>
<p>Since many pieces of code create tiny subroutines consisting of only a few ops, and since a huge slab would be quite a bit of baggage for those to carry around, the first slab is always very small. To avoid allocating too many slabs for a single CV, each subsequent slab is twice the size of the previous.</p>
<p>Smartmatch expects to be able to allocate an op at run time, run it, and then throw it away. For that to work the op is simply malloced when &quot;PL_compcv&quot; hasn't been set up. So all slab-allocated ops are marked as such (&quot;-&gt;op_slabbed&quot;), to distinguish them from malloced ops.</p> <h2>AUTHORS</h2>
<p>Until May 1997, this document was maintained by Jeff Okamoto &lt;okamoto@corp.hp.com&gt;. It is now maintained as part of Perl itself by the Perl 5 Porters &lt;perl5-porters@perl.org&gt;.</p>
<p>With lots of help and suggestions from Dean Roehrich, Malcolm Beattie, Andreas Koenig, Paul Hudson, Ilya Zakharevich, Paul Marquess, Neil Bowers, Matthew Green, Tim Bunce, Spider Boardman, Ulrich Pfeifer, Stephen McCamant, and Gurusamy Sarathy.</p> <h2>SEE ALSO</h2>
<p>perlapi, perlintern, perlxs, perlembed</p>
