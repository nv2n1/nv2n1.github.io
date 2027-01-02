---
title: "c2dec(1)"
name: "c2dec"
section: "1"
letter: "c"
url: "/docs/linux/man/1-c2dec/"
description: "c2dec – codec2 testing framework"
---

<p>c2dec – codec2 testing framework</p> <h2>DESCRIPTION</h2>
<p>Codec2 test and evaluation program</p> <h2>USAGE</h2>
<p>c2dec 3200|2400|1600|1400}1300|1200 InputFile OutputRawFile [OPTIONS]</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>--ber</b></dt> 
<dd>Set bit error rate (float)</dd> 
<dt><b>--startbit</b></dt> 
<dd>set start bit (integer)</dd> 
<dt><b>--endbit</b></dt> 
<dd>set stop bit (integer)</dd> 
<dt><b>--berfile</b></dt> 
<dd>specify berfile (file name string)</dd> 
<dt><b>--natural</b></dt> 
<dd>use natural binary code (default is gray code)</dd> 
<dt><b>--dump</b></dt> 
<dd>specify dump file (file name string)</dd>
</dl>
<p>Decodes a file of bits to a file of raw speech samples using codec2.</p> <h2>SEE ALSO</h2>
<p>c2demo(1) c2enc(1) c2sim(1) fdmdv_demod(1) fdmdv_interleave(1) fdmdv_mod(1) fdmdv_put_test_bits(1) fec_dec(1) fec_enc(1) insert_errors(1)</p>
