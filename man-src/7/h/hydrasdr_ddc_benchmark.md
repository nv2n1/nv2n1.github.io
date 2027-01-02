---
title: "hydrasdr_ddc_benchmark(7)"
name: "hydrasdr_ddc_benchmark"
section: "7"
letter: "h"
url: "/docs/linux/man/7-hydrasdr_ddc_benchmark/"
description: "hydrasdr_ddc_benchmark – HydraSDR DDC Benchmark Tool."
---

<p>hydrasdr_ddc_benchmark – HydraSDR DDC Benchmark Tool.</p> <h2>DESCRIPTION</h2>
<p>HydradSDR Device DDC benchmark performance.</p>
<p>This tool benchmarks the DDC (Digital Down Converter) implementations. DDC converts real ADC samples to complex I/Q samples with 2:1 decimation.</p> <h2>USAGE</h2>
<p>hydrasdr_ddc_benchmark [options]</p> <h2>OPTIONS</h2>
<p>-h Show this help</p>
<p>-l List available DDC algorithms</p>
<p>-a &lt;name&gt; Benchmark specific algorithm only</p>
<p>-n &lt;num&gt; Number of iterations (default: 10)</p>
<p>-v Run correctness verification only (no benchmark)</p> <h2>AUTHORS</h2><p> <b>HydraSDR RFOne</b> <br/> was primarily written by Benjamin VERNOUX.</p> <h2>SEE ALSO</h2>
<p>Package documentation in /usr/share/doc/hydrasdr-tools/</p>
<p>For more information visit https://www.hydrasdr.com</p>
