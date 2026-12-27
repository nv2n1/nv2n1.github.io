---
title: "OPENSSL_riscvcap(3)"
name: "openssl_riscvcap"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_riscvcap/"
description: "OPENSSL_riscvcap – the RISC-V processor capabilities vector"
---

<p>OPENSSL_riscvcap – the RISC-V processor capabilities vector</p> <h2>SYNOPSIS</h2>
<pre><code> env OPENSSL_riscvcap=... &lt;application&gt;</code></pre><h2>DESCRIPTION</h2>
<p>libcrypto supports RISC-V instruction set extensions. These extensions are denoted by individual extension names in the capabilities vector. For Linux platform, when libcrypto is initialized, the results returned by the RISC-V Hardware Probing syscall (hwprobe) are stored in the vector. Otherwise all capabilities are disabled.</p>
<p>To override the set of instructions available to an application, you can set the <b>OPENSSL_riscvcap</b> environment variable before you start the application.</p>
<p>The environment variable is similar to the RISC-V ISA string defined in the RISC-V Instruction Set Manual. It is case insensitive. Though due to the limit of the environment variable parser inside libcrypto, an extension must be prefixed with an underscore to make it recognizable. This also applies to the Vector extension.</p>

<pre> OPENSSL_riscvcap=&quot;rv64gc_v_zba_zbb_zbs...&quot;
</pre>
<p>Note that extension implication is currently not implemented. For example, when &quot;rv64gc_b&quot; is provided as the environment variable, zba/zbb/zbs would not be implied in the capability vector.</p>
<p>Currently only these extensions are recognized:</p>
<dl> 
<dt>ZBA</dt> 
<dd>Address Generation <p>Could be detected using hwprobe for Linux kernel &gt;= 6.5</p> </dd> 
<dt>ZBB</dt> 
<dd>Basic bit-manipulation <p>Could be detected using hwprobe for Linux kernel &gt;= 6.5</p> </dd> 
<dt>ZBC</dt> 
<dd>Carry-less multiplication <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZBS</dt> 
<dd>Single-bit instructions <p>Could be detected using hwprobe for Linux kernel &gt;= 6.5</p> </dd> 
<dt>ZBKB</dt> 
<dd>Bit-manipulation for Cryptography <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZBKC</dt> 
<dd>Carry-less multiplication for Cryptography <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZBKX</dt> 
<dd>Crossbar permutations <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZKND</dt> 
<dd>NIST Suite: AES Decryption <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZKNE</dt> 
<dd>NIST Suite: AES Encryption <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZKNH</dt> 
<dd>NIST Suite: Hash Function Instructions <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZKSED</dt> 
<dd>ShangMi Suite: SM4 Block Cipher Instructions <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZKSH</dt> 
<dd>ShangMi Suite: SM3 Hash Function Instructions <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZKR</dt> 
<dd>Entropy Source Extension</dd> 
<dt>ZKT</dt> 
<dd>Data Independent Execution Latency <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>V</dt> 
<dd>Vector Extension for Application Processors <p>Could be detected using hwprobe for Linux kernel &gt;= 6.5</p> </dd> 
<dt>ZVBB</dt> 
<dd>Vector Basic Bit-manipulation <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZVBC</dt> 
<dd>Vector Carryless Multiplication <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZVKB</dt> 
<dd>Vector Cryptography Bit-manipulation <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZVKG</dt> 
<dd>Vector GCM/GMAC <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZVKNED</dt> 
<dd>NIST Suite: Vector AES Block Cipher <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZVKNHA</dt> 
<dd>NIST Suite: Vector SHA-2 Secure Hash <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZVKNHB</dt> 
<dd>NIST Suite: Vector SHA-2 Secure Hash <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZVKSED</dt> 
<dd>ShangMi Suite: SM4 Block Cipher <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd> 
<dt>ZVKSH</dt> 
<dd>ShangMi Suite: SM3 Secure Hash <p>Could be detected using hwprobe for Linux kernel &gt;= 6.8</p> </dd>
</dl> <h2>RETURN VALUES</h2>
<p>Not available.</p> <h2>EXAMPLES</h2>
<p>Check currently detected capabilities</p>

<pre> $ openssl info -cpusettings
 OPENSSL_riscvcap=RV64GC_ZBA_ZBB_ZBC_ZBS_V vlen:256
</pre>
<p>Note: The first word in the displayed capabilities is the RISC-V base architecture value, which is derived from the compiler configuration. It is therefore not overridable by the environment variable. When the V extension is given the riscv_vlen value is always displayed, there is no way to override the riscv_vlen by the environment variable.</p>
<p>Disables all instruction set extensions:</p>

<pre> export OPENSSL_riscvcap=&quot;rv64gc&quot;
</pre>
<p>Only enable the vector extension:</p>

<pre> export OPENSSL_riscvcap=&quot;rv64gc_v&quot;
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
