---
title: "rs(3)"
name: "rs"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rs/"
description: "init_rs_int, encode_rs_int, decode_rs_int, free_rs_int, init_rs_char, encode_rs_char, decode_rs_char, free_rs_char, encode_rs_8, decode_rs_8, encode_rs_ccsds, decode_rs_ccsds – Reed-Solomon encoding/decoding"
---

<p>init_rs_int, encode_rs_int, decode_rs_int, free_rs_int, init_rs_char, encode_rs_char, decode_rs_char, free_rs_char, encode_rs_8, decode_rs_8, encode_rs_ccsds, decode_rs_ccsds – Reed-Solomon encoding/decoding</p> <h2>SYNOPSIS</h2>
<pre><code>#include "fec.h"
void *init_rs_int(int symsize,int gfpoly,int fcr,int prim,
     int nroots,int pad);
void encode_rs_int(void *rs,unsigned int *data,unsigned int *parity);
int decode_rs_int(void *rs,unsigned int *data,int *eras_pos,int no_eras);
void free_rs_int(void *rs);
void *init_rs_char(int symsize,int gfpoly,int fcr,int prim,
     int nroots,int pad);
void encode_rs_char(void *rs,unsigned char *data,
     unsigned char *parity);
int decode_rs_char(void *rs,unsigned char *data,int *eras_pos,
     int no_eras);
void free_rs_char(void *rs);
void encode_rs_8(unsigned char *data,unsigned char *parity,
     int pad);
int decode_rs_8(unsigned char *data,int *eras_pos,int no_eras,
     int pad);
void encode_rs_ccsds(unsigned char *data,unsigned char *parity,
     int pad);
int decode_rs_ccsds(unsigned char *data,int *eras_pos,int no_eras,
     int pad);
unsigned char Taltab[256];
unsigned char Tal1tab[256];</code></pre><h2>DESCRIPTION</h2>
<p>These functions implement Reed-Solomon error control encoding and decoding. For optimal performance in a variety of applications, three sets of functions are supplied. To access these functions, add &quot;-lfec&quot; to your linker command line.</p>
<p>The functions with names ending in <b>_int</b> handle data in unsigned integer arrays, permitting arbitrarily large codewords limited only by machine resources.</p>
<p>The functions with names ending in <b>_char</b> take unsigned char arrays and can handle codes with symbols of 8 bits or less (i.e., with codewords of 255 symbols or less).</p>
<p><b>encode_rs_8</b> and <b>decode_rs_8</b> implement a specific (255,223) code with 8-bit symbols specified by the CCSDS: a field generator of 1 + X + X^2 + X^7 + X^8 and a code generator with first consecutive root = 112 and a primitive element of 11. These functions use the conventional polynomial form, <i>not</i> the dual-basis specified in the CCSDS standard, to represent symbols. This code may be shortened by giving a non-zero <b>pad</b> value to produce a (255-<b>pad</b>,223-<b>pad</b>) code. The padding will consist of the specified number of zeroes at the front of the full codeword.</p>
<p>For full CCSDS compatibility, <b>encode_rs_ccsds</b> and <b>decode_rs_ccsds</b> are provided. These functions use two lookup tables, <b>Taltab</b> to convert from conventional to dual-basis, and <b>Tal1tab</b> to perform the inverse mapping from dual-basis to conventional form, before and after calls to <b>encode_rs_8</b> and <b>decode_rs_8</b>.</p>
<p>The <b>_8</b> and <b>_ccsds</b> functions do not require initialization.</p>
<p>To use the general purpose RS encoder or decoder (i.e., the <b>_char</b> or <b>_int</b> versions), the user must first call <b>init_rs_int</b> or <b>init_rs_char</b> as appropriate. The arguments are as follows:</p>
<p><b>symsize</b> gives the symbol size in bits, up to 8 for <b>init_rs_char</b> or 32 for <b>init_rs_int</b> on a machine with 32-bit ints (though such a huge code would exhaust memory limits on a 32-bit machine). The resulting Reed-Solomon code word will have 2^<b>symsize</b> - 1 symbols, each containing <b>symsize</b> bits. The codeword may be shortened with the <b>pad</b> parameter described below.</p>
<p><b>gfpoly</b> gives the extended Galois field generator polynomial coefficients, with the 0th coefficient in the low order bit. The polynomial <i>must</i> be primitive; if not, the call will fail and NULL will be returned.</p>
<p><b>fcr</b> gives, in index form, the first consecutive root of the Reed Solomon code generator polynomial.</p>
<p><b>prim</b> gives, in index form, the primitive element in the Galois field used to generate the Reed Solomon code generator polynomial.</p>
<p><b>nroots</b> gives the number of roots in the Reed Solomon code generator polynomial. This equals the number of parity symbols per code block.</p>
<p><b>pad</b> gives the number of leading symbols in the codeword that are implicitly padded to zero in a shortened code block.</p>
<p>The resulting Reed-Solomon code has parameters (N,K), where N = 2^<b>symsize</b> - <b>pad</b> - 1 and K = N-<b>nroots</b>.</p>
<p>The <b>encode_rs_char</b> and <b>encode_rs_int</b> functions accept the pointer returned by <b>init_rs_char</b> or <b>init_rs_int</b>, respectively, to encode a block of data using the specified code. The input data array is expected to contain K symbols (of <b>symsize</b> bits each, right justified in each char or int) and <b>nroots</b> parity symbols will be placed into the <b>parity</b> array, right justified.</p>
<p>The <b>decode_</b> functions correct the errors in a Reed-Solomon codeword of N symbols up to the capability of the code. An optional list of &quot;erased&quot; symbol indices may be given in the <b>eras_pos</b> array to assist the decoder; this parameter may be NULL if no erasures are given. The number of erased symbols must be given in the <b>no_eras</b> parameter.</p>
<p>To maximize performance, the encode and decode functions perform no &quot;sanity checking&quot; of their inputs. Decoder failure may result if <b>eras_pos</b> contains duplicate entries, and both encoder and decoder will fail if an input symbol exceeds its allowable range. (Symbol range overflow cannot occur with the <b>_8</b> or <b>_ccsds</b> functions, or with the <b>_char</b> functions when 8-bit symbols are specified.)</p>
<p>The decoder corrects the symbols &quot;in place&quot;, returning the number of symbols in error. If the codeword is uncorrectable, then a negative number is returned and the data block is unchanged. If <b>eras_pos</b> is non-null, it is used to return a list of corrected symbol positions, in no particular order. This means that the array passed through this parameter <i>must</i> have at least <b>nroots</b> elements to prevent a possible buffer overflow.</p>
<p>The <b>free_rs_int</b> and <b>free_rs_char</b> functions free the internal space allocated by the <b>init_rs_int</b> and <b>init_rs_char</b> functions, respecitively.</p>
<p>The functions <b>encode_rs_8</b> and <b>decode_rs_8</b> do not have corresponding <b>init</b> and <b>free</b>, nor do they take the <b>rs</b> argument accepted by the other functions as their parameters are statically compiled. These functions implement a code equivalent to calling</p>
<p><b>init_rs_char</b>(8,0x187,112,11,32,pad);</p>
<p>and using the resulting pointer with <b>encode_rs_char</b> and <b>decode_rs_char</b>.</p>
 <h2>RETURN VALUES</h2>
<p><b>init_rs_int</b> and <b>init_rs_char</b> return a pointer to an internal control structure that must be passed to the corresponding encode, decode and free functions. These functions return NULL on error.</p>
<p>The <b>decode_</b> functions return a count of corrected symbols, or a negative number if the block was uncorrectible. Note that &quot;erased&quot; symbols do not count as corrected symbols unless the symbol at the erased position was corrupted.</p>
 <h2>AUTHOR</h2>
<p>Phil Karn, KA9Q (karn@ka9q.net), based heavily on earlier work by Robert Morelos-Zaragoza (robert@spectra.eng.hawaii.edu) and Hari Thirumoorthy (harit@spectra.eng.hawaii.edu). Extra improvements suggested by Detmar Welz (dwelz@web.de).</p>
 <h2>COPYRIGHT</h2>
<p>Copyright 2004, Phil Karn, KA9Q. May be used under the terms of the GNU Lesser General Public License (LGPL).</p>
 <h2>SEE ALSO</h2>
<p>CCSDS 101.0-B-6: Telemetry Channel Coding. http://www.ccsds.org/documents/101x0b6.pdf</p>
 <h2>NOTE</h2>
<p>CCSDS chose the &quot;dual basis&quot; symbol representation because it simplified the implementation of a Reed-Solomon encoder in dedicated hardware. However, this approach holds no advantages for a software implementation on a general purpose computer, so use of the dual basis is recommended only if compatibility with the CCSDS standard is needed, e.g., to decode data from an existing spacecraft using the CCSDS standard. If you just want a fast (255,223) RS codec without needing to interoperate with a CCSDS standard code, use <b>encode_rs_8</b> and <b>decode_rs_8</b>.</p>
