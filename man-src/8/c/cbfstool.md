---
title: "cbfstool(8)"
name: "cbfstool"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cbfstool/"
description: "cbfstool – Management utility for CBFS formatted ROM images (coreboot tools)"
---

<p>cbfstool – Management utility for CBFS formatted ROM images (coreboot tools)</p> <h2>SYNOPSIS</h2>
<pre><code>cbfstool [-h]
cbfstool FILE COMMAND [-v] [PARAMETERS]...</code></pre><h2>DESCRIPTION</h2>
<p>Management utility for CBFS formatted ROM images</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-H</b> header_offset</dt> 

</dl>
<p>Do not search for header; use this offset*</p>
<p><b>-T</b></p>
<p>Output top-aligned memory address</p>
<p><b>-u</b></p>
<p>Accept short data; fill upward/from bottom</p>
<dl> 
<dt><b>-d</b></dt> 

</dl>
<p>Accept short data; fill downward/from top</p>
<dl> 
<dt><b>-F</b></dt> 

</dl>
<p>Force action</p>
<dl> 
<dt><b>-g</b></dt> 

</dl>
<p>Generate position and alignment arguments</p>
<dl> 
<dt><b>-U</b></dt> 

</dl>
<p>Unprocessed; don't decompress or make ELF</p>
<dl> 
<dt><b>-v</b></dt> 

</dl>
<p>Provide verbose output (<b>-v</b>=<i>INFO</i> <b>-vv</b>=<i>DEBUG</i> output)</p>
<dl> 
<dt><b>-h</b></dt> 

</dl>
<p>Display this help message</p>
<dl> 
<dt><b>--ext-win-base</b></dt> 

</dl>
<p>Base of extended decode window in host address space(x86 only)</p>
<dl> 
<dt><b>--ext-win-size</b></dt> 

</dl>
<p>Size of extended decode window in host address space(x86 only)</p> <h3>COMMANDS</h3>
<dl> 
<dt><i>add</i> [-r image,regions] <b>-f</b> FILE <b>-n</b> NAME <b>-t</b> TYPE [-A hash]</dt> 
<dd>[-c compression] [-b base-address | <b>-a</b> alignment] [-p padding size] [-y|--xip if TYPE is FSP] [-j topswap-size] (Intel CPUs only) [--ibb] [--ext-win-base win-base <b>--ext-win-size</b> win-size] <p>Add a component</p> <p><b>-j</b> valid size: 0x10000 0x20000 0x40000 0x80000 0x100000</p> </dd> 
<dt><i>add-payload</i> [-r image,regions] <b>-f</b> FILE <b>-n</b> NAME [-A hash]</dt> 
<dd>[-c compression] [-b base-address] (linux specific: [-C cmdline] [-I initrd]) <p>Add a payload to the ROM</p> </dd> 
<dt><i>add-stage</i> [-r image,regions] <b>-f</b> FILE <b>-n</b> NAME [-A hash]</dt> 
<dd>[-c compression] [-b base] [-S comma-separated-section(s)-to-ignore] [-a alignment] [-Q|--pow2page] [-y|--xip] [--ibb] [--ext-win-base win-base <b>--ext-win-size</b> win-size] <p>Add a stage to the ROM</p> </dd> 
<dt><i>add-flat-binary</i> [-r image,regions] <b>-f</b> FILE <b>-n</b> NAME</dt> 
<dd>[-A hash] <b>-l</b> load-address <b>-e</b> entry-point [-c compression] [-b base] <p>Add a 32bit flat mode binary</p> </dd> 
<dt><i>add-int</i> [-r image,regions] <b>-i</b> INTEGER <b>-n</b> NAME [-b base]</dt> 
<dd> <p>Add a raw 64-bit integer value</p> </dd> 
<dt><i>add-master-header</i> [-r image,regions] [-j topswap-size] (Intel CPUs only)</dt> 
<dd> <p>Add a legacy CBFS master header</p> </dd> 
<dt><i>remove</i> [-r image,regions] <b>-n</b> NAME</dt> 
<dd> <p>Remove a component</p> </dd> 
<dt><i>compact</i> <b>-r</b> image,regions</dt> 
<dd> <p>Defragment CBFS image.</p> </dd> 
<dt><i>copy</i> <b>-r</b> image,regions <b>-R</b> source-region</dt> 
<dd> <p>Create a copy (duplicate) cbfs instance in fmap</p> </dd> 
<dt><i>create</i> <b>-m</b> ARCH <b>-s</b> size [-b bootblock offset]</dt> 
<dd>[-o CBFS offset] [-H header offset] [-B bootblock] <p>Create a legacy ROM file with CBFS master header*</p> </dd> 
<dt><i>create</i> <b>-M</b> flashmap [-r list,of,regions,containing,cbfses]</dt> 
<dd> <p>Create a new-style partitioned firmware image</p> </dd> 
<dt><i>layout</i> [-w]</dt> 
<dd> <p>List mutable (or, with <b>-w</b>, readable) image regions</p> </dd> 
<dt><i>print</i> [-r image,regions] [-k]</dt> 
<dd> <p>Show the contents of the ROM</p> </dd> 
<dt><i>extract</i> [-r image,regions] [-m ARCH] <b>-n</b> NAME <b>-f</b> FILE [-U]</dt> 
<dd> <p>Extracts a file from ROM</p> </dd> 
<dt><i>write</i> [-F] <b>-r</b> image,regions <b>-f</b> file [-u | <b>-d]</b> [-i int]</dt> 
<dd> <p>Write file into same-size [or larger] raw region</p> </dd> 
<dt><i>read</i> [-r fmap-region] <b>-f</b> file</dt> 
<dd> <p>Extract raw region contents into binary file</p> </dd> 
<dt><i>truncate</i> [-r fmap-region]</dt> 
<dd> <p>Truncate CBFS and print new size on stdout</p> </dd> 
<dt><i>expand</i> [-r fmap-region]</dt> 
<dd> <p>Expand CBFS to span entire region</p> </dd>
</dl> <h3>OFFSETS</h3>
<p>Numbers accompanying <b>-b</b>, <b>-H</b>, and <b>-o</b> switches* may be provided in two possible formats: if their value is greater than 0x80000000, they are interpreted as a top-aligned x86 memory address; otherwise, they are treated as an offset into flash.</p> <h3>ARCHITECTURES</h3>
<p>arm64, arm, mips, ppc64, power8, riscv, x86, unknown</p> <h3>TYPES</h3>
<p>bootblock, cbfs header, legacy stage, stage, simple elf, fit_payload, optionrom, bootsplash, raw, vsa, mbi, microcode, intel_fit, fsp, mrc, cmos_default, cmos_layout, spd, mrc_cache, mma, efi, struct, deleted, null, amdfw</p>
<p><b>Note</b> that these actions and switches are only valid when working with legacy images whose structure is described primarily by a CBFS master header. New-style images, in contrast, exclusively make use of an FMAP to describe their layout: this must minimally contain an 'FMAP' section specifying the location of this FMAP itself and a 'COREBOOT' section describing the primary CBFS. It should also be noted that, when working with such images, the <b>-F</b> and <b>-r</b> switches default to 'COREBOOT' for convenience, and the <b>-b</b> switch becomes relative to the selected CBFS region's lowest address. The one exception to this rule is the top-aligned address, which is always relative to the end of the entire image rather than relative to the local region; this is true for for both input (sufficiently large) and output (<b>-T</b>) data.</p> <h2>AUTHORS</h2>
<pre>coresystems GmbH.
Man page written by Ahmad Khalifa.</pre>
