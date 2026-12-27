---
title: "OPENSSL_ia32cap(3)"
name: "openssl_ia32cap"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_ia32cap/"
description: "OPENSSL_ia32cap – the x86[_64] processor capabilities vector"
---

<p>OPENSSL_ia32cap – the x86[_64] processor capabilities vector</p> <h2>SYNOPSIS</h2>
<pre><code> env OPENSSL_ia32cap=... &lt;application&gt;</code></pre><h2>DESCRIPTION</h2>
<p>OpenSSL supports a range of x86[_64] instruction set extensions and features. These extensions are denoted by individual bits or groups of bits stored internally as ten 32-bit capability vectors and for simplicity represented logically below as five 64-bit vectors. This logical vector (LV) representation is used to streamline the definition of the OPENSSL_ia32cap environment variable.</p>
<p>Upon toolkit initialization, the capability vectors are populated through successive executions of the CPUID instruction, after which any OPENSSL_ia32cap environment variable capability bit modifications are applied. After toolkit initialization is complete, populated vectors are then used to choose between different code paths to provide optimal performance across a wide range of x86[_64] based processors.</p>
<p>Further CPUID information can be found in the Intel(R) Architecture Instruction Set Extensions Programming Reference, and the AMD64 Architecture Programmer's Manual (Volume 3).</p> <h3>Notable Capability Bits for LV0</h3>
<p>The following are notable capability bits from logical vector 0 (LV0) resulting from the following execution of CPUID.(EAX=01H).EDX and CPUID.(EAX=01H).ECX:</p>
<dl> 
<dt>bit #0+4 denoting presence of Time-Stamp Counter;</dt> 
 
<dt>bit #0+19 denoting availability of CLFLUSH instruction;</dt> 
 
<dt>bit #0+20, reserved by Intel, is used to choose among RC4 code paths;</dt> 
 
<dt>bit #0+23 denoting MMX support;</dt> 
 
<dt>bit #0+24, FXSR bit, denoting availability of XMM registers;</dt> 
 
<dt>bit #0+25 denoting SSE support;</dt> 
 
<dt>bit #0+26 denoting SSE2 support;</dt> 
 
<dt>bit #0+28 denoting Hyperthreading, which is used to distinguish cores with shared cache;</dt> 
 
<dt>bit #0+30, reserved by Intel, denotes specifically Intel CPUs;</dt> 
 
<dt>bit #0+33 denoting availability of PCLMULQDQ instruction;</dt> 
 
<dt>bit #0+41 denoting SSSE3, Supplemental SSE3, support;</dt> 
 
<dt>bit #0+43 denoting AMD XOP support (forced to zero on non-AMD CPUs);</dt> 
 
<dt>bit #0+54 denoting availability of MOVBE instruction;</dt> 
 
<dt>bit #0+57 denoting AES-NI instruction set extension;</dt> 
 
<dt>bit #0+58, XSAVE bit, lack of which in combination with MOVBE is used to identify Atom Silvermont core;</dt> 
 
<dt>bit #0+59, OSXSAVE bit, denoting availability of YMM registers;</dt> 
 
<dt>bit #0+60 denoting AVX extension;</dt> 
 
<dt>bit #0+62 denoting availability of RDRAND instruction;</dt> 

</dl> <h3>Notable Capability Bits for LV1</h3>
<p>The following are notable capability bits from logical vector 1 (LV1) resulting from the following execution of CPUID.(EAX=07H,ECX=0H).EBX and CPUID.(EAX=07H,ECX=0H).ECX:</p>
<dl> 
<dt>bit #64+3 denoting availability of BMI1 instructions, e.g. ANDN;</dt> 
 
<dt>bit #64+5 denoting availability of AVX2 instructions;</dt> 
 
<dt>bit #64+8 denoting availability of BMI2 instructions, e.g. MULX and RORX;</dt> 
 
<dt>bit #64+16 denoting availability of AVX512F extension;</dt> 
 
<dt>bit #64+17 denoting availability of AVX512DQ extension;</dt> 
 
<dt>bit #64+18 denoting availability of RDSEED instruction;</dt> 
 
<dt>bit #64+19 denoting availability of ADCX and ADOX instructions;</dt> 
 
<dt>bit #64+21 denoting availability of AVX512IFMA extension;</dt> 
 
<dt>bit #64+29 denoting availability of SHA extension;</dt> 
 
<dt>bit #64+30 denoting availability of AVX512BW extension;</dt> 
 
<dt>bit #64+31 denoting availability of AVX512VL extension;</dt> 
 
<dt>bit #64+41 denoting availability of VAES extension;</dt> 
 
<dt>bit #64+42 denoting availability of VPCLMULQDQ extension;</dt> 

</dl> <h3>Notable Capability Bits for LV2</h3>
<p>The following are notable capability bits from logical vector 2 (LV2) resulting from the following execution of CPUID.(EAX=07H,ECX=0H).EDX and CPUID.(EAX=07H,ECX=1H).EAX:</p>
<dl> 
<dt>bit #128+15 denoting availability of Hybrid CPU;</dt> 
 
<dt>bit #128+29 denoting support for IA32_ARCH_CAPABILITIES MSR;</dt> 
 
<dt>bit #128+32 denoting availability of SHA512 extension;</dt> 
 
<dt>bit #128+33 denoting availability of SM3 extension;</dt> 
 
<dt>bit #128+34 denoting availability of SM4 extension;</dt> 
 
<dt>bit #128+55 denoting availability of AVX-IFMA extension;</dt> 

</dl> <h3>Notable Capability Bits for LV3</h3>
<p>The following are notable capability bits from logical vector 3 (LV3) resulting from the following execution of CPUID.(EAX=07H,ECX=1H).EDX and CPUID.(EAX=07H,ECX=1H).EBX:</p>
<dl> 
<dt>bit #192+19 denoting availability of AVX10 Converged Vector ISA extension;</dt> 
 
<dt>bit #192+21 denoting availability of APX_F extension;</dt> 

</dl> <h3>Notable Capability Bits for LV4</h3>
<p>The following are notable capability bits from logical vector 4 (LV4) resulting from the following execution of CPUID.(EAX=07H,ECX=1H).ECX and CPUID.(EAX=24H,ECX=0H).EBX:</p>
<dl> 
<dt>bits #256+32+[0:7] denoting AVX10 Converged Vector ISA Version (8 bits);</dt> 
 
<dt>bit #256+48 denoting AVX10 XMM support;</dt> 
 
<dt>bit #256+49 denoting AVX10 YMM support;</dt> 
 
<dt>bit #256+50 denoting AVX10 ZMM support;</dt> 

</dl> <h3>OPENSSL_ia32cap environment variable</h3>
<p>The <b>OPENSSL_ia32cap</b> environment variable provides a mechanism to override the default capability vector values at library initialization time. The variable consists of a series of 64-bit numbers representing each of the logical vectors (LV) described above. Each value is delimited by a '<b>:</b>'. Decimal/Octal/Hexadecimal values representations are supported.</p>
<p>&quot;env OPENSSL_ia32cap=LV0:LV1:LV2:LV3:LV4&quot;</p>
<p>Used in this form, each non-null logical vector will *overwrite* the entire corresponding capability vector pair with the provided value. To keep compatibility with the behaviour of the original OPENSSL_ia32cap environment variable &lt;env OPENSSL_ia32cap=LV0:LV1&gt;, the next capability vector pairs will be set to zero.</p>
<p>To illustrate, the following will zero all capability bits in logical vectors 1 and further (disable all post-AVX extensions):</p>
<p>&quot;env OPENSSL_ia32cap=:0&quot;</p>
<p>The following will zero all capability bits in logical vectors 2 and further:</p>
<p>&quot;env OPENSSL_ia32cap=::0&quot;</p>
<p>The following will zero all capability bits only in logical vector 1: &quot;env OPENSSL_ia32cap=:0::::&quot;</p>
<p>A more likely usage scenario would be to disable specific instruction set extensions. The '<b>~</b>' character is used to specify a bit mask of the extensions to be disabled for a particular logical vector.</p>
<p>To illustrate, the following will disable AVX2 code paths and further extensions:</p>
<p>&quot;env OPENSSL_ia32cap=:~0x20000000000&quot;</p>
<p>The following will disable AESNI (LV0 bit 57) and VAES (LV1 bit 41) extensions and therefore any code paths using those extensions but leave the rest of the logical vectors unchanged:</p>
<p>&quot;env OPENSSL_ia32cap=~0x200000000000000:~0x20000000000:~0x0:~0x0:~0x0&quot;</p> <h2>NOTES</h2>
<p>Not all capability bits are copied from CPUID output verbatim. An example of this is the somewhat less intuitive clearing of LV0 bit #28, or ~0x10000000 in the &quot;environment variable&quot; terms. It has been adjusted to reflect whether or not the data cache is actually shared between logical cores. This in turn affects the decision on whether or not expensive countermeasures against cache-timing attacks are applied, most notably in AES assembler module.</p> <h2>RETURN VALUES</h2>
<p>Not available.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
