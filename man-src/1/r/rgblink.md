---
title: "rgblink(1)"
name: "rgblink"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rgblink/"
description: "rgblink – Game Boy linker"
---

<p><code>rgblink</code> – Game Boy linker</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rgblink</code></td> <td>[<code>-dhMtVvwx</code>] [<code>-B</code> <var>param</var>] [<code>--color</code> <var>when</var>] [<code>-l</code> <var>linker_script</var>] [<code>-m</code> <var>map_file</var>] [<code>-n</code> <var>sym_file</var>] [<code>-O</code> <var>overlay_file</var>] [<code>-o</code> <var>out_file</var>] [<code>-p</code> <var>pad_value</var>] [<code>-S</code> <var>spec</var>] [<code>-W</code> <var>warning</var>] <var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>rgblink</code> program links RGB object files, typically created by rgbasm(1), into a single Game Boy ROM file. The object file format is documented in rgbds(5).</p>
<p>ROM0 sections are placed in the first 16 KiB of the output ROM, and ROMX sections are placed in any 16 KiB “bank” except the first. If your ROM will only be 32 KiB, you can use the <code>-t</code> option to change this.</p>
<p>Similarly, WRAM0 sections are placed in the first 4 KiB of WRAM (“bank 0”), and WRAMX sections are placed in any bank of the last 4 KiB. If your ROM doesn't use banked WRAM, you can use the <code>-w</code> option to change this.</p>
<p>Also, if your ROM is designed for a monochrome Game Boy, you can make sure that you don't use any incompatible section by using the <code>-d</code> option, which implies <code>-w</code> but also prohibits the use of banked VRAM.</p> <h2>ARGUMENTS</h2>
<p><code>rgblink</code> accepts the usual short and long options, such as <code>-V</code> and <code>--version</code>. Options later in the command line override those set earlier, except for when duplicate options are considered an error. Options can be abbreviated as long as the abbreviation is unambiguous: <code>--verb</code> is <code>--verbose</code>, but <code>--ver</code> is invalid because it could also be <code>--version</code>.</p>
<p>Unless otherwise noted, passing ‘<code>-</code>’ (a single dash) as a file name makes <code>rgblink</code> use standard input (for input files) or standard output (for output files). To suppress this behavior, and open a file in the current directory actually called ‘<code>-</code>’, pass ‘<code>./-</code>’ instead. Using standard input or output for more than one file in a single command may produce unexpected results.</p>
<p><code>rgblink</code> accepts decimal, hexadecimal, octal, and binary for numeric option arguments. Decimal numbers are written as usual; hexadecimal numbers must be prefixed with either ‘<code>$</code>’ or ‘<code>0x</code>’; octal numbers must be prefixed with either ‘<code>&amp;</code>’ or ‘<code>0o</code>’; and binary numbers must be prefixed with either ‘<code>%</code>’ or ‘<code>0b</code>’. (The prefixes ‘<code>$</code>’ and ‘<code>&amp;</code>’ will likely need escaping or quoting to avoid being interpreted by the shell.) Leading zeros (after the base prefix, if any) are accepted, and letters are not case-sensitive. For example, all of these are equivalent: ‘<code>42</code>’, ‘<code>042</code>’, ‘<code>0x2A</code>’, ‘<code>0X2A</code>’, ‘<code>0x2a</code>’, ‘<code>&amp;52</code>’, ‘<code>0o52</code>’, ‘<code>0O052</code>’, ‘<code>0b00101010</code>’, ‘<code>0B101010</code>’.</p>
<p>The following options are accepted:</p>
<dl> 
<dt><code>-B</code> <var>param</var>, <code>--backtrace</code> <var>param</var></dt> 
<dd>Configures how location backtraces are printed if warnings or errors occur. This flag may be specified multiple times with different parameters that combine meaningfully. If <var>param</var> is a positive number, it specifies the maximum backtrace depth, abbreviating deeper ones. Other valid parameter values are the following: <dl> 
<dt><code>0</code></dt> 
<dd>Do not limit the maximum backtrace depth; this is the default.</dd> 
<dt><code>all</code></dt> 
<dd>Force all locations to be printed, even &quot;quiet&quot; ones (see “Excluding locations from backtraces” in rgbasm(5) for details).</dd> 
<dt><code>no-all</code></dt> 
<dd>Do not print &quot;quieted&quot; locations in backtraces; this is the default.</dd> 
<dt><code>collapse</code></dt> 
<dd>Print all locations on one line.</dd> 
<dt><code>no-collapse</code></dt> 
<dd>Print one location per line; this is the default.</dd> </dl> </dd> 
<dt><code>--color</code> <var>when</var></dt> 
<dd>Specify when to highlight warning and error messages with color: ‘<code>always</code>’, ‘<code>never</code>’, or ‘<code>auto</code>’. ‘<code>auto</code>’ determines whether to use colors based on the ‘<code><a href="https://no-color.org/">NO_COLOR</a></code>’ or ‘<code><a href="https://force-color.org/">FORCE_COLOR</a></code>’ environment variables, or whether the output is to a TTY.</dd> 
<dt><code>-d</code>, <code>--dmg</code></dt> 
<dd>Enable DMG mode. Prohibit the use of sections that doesn't exist on a DMG, such as VRAM bank 1. This option automatically enables <code>-w</code>.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print help text for the program and exit. (Help text wraps to the value of the <code>COLUMNS</code> environment variable if that is defined as nonzero; or else to the console window width if output is to a TTY.)</dd> 
<dt><code>-l</code> <var>linker_script</var>, <code>--linkerscript</code> <var>linker_script</var></dt> 
<dd>Specify a linker script file that tells the linker how sections must be placed in the ROM. The attributes assigned in the linker script must be consistent with any assigned in the code. See rgblink(5) for more information about the linker script format.</dd> 
<dt><code>-M</code>, <code>--no-sym-in-map</code></dt> 
<dd>If specified, the map file will not list symbols, only sections.</dd> 
<dt><code>-m</code> <var>map_file</var>, <code>--map</code> <var>map_file</var></dt> 
<dd>Write a map file to the given filename, listing how sections and symbols were assigned.</dd> 
<dt><code>-n</code> <var>sym_file</var>, <code>--sym</code> <var>sym_file</var></dt> 
<dd>Write a symbol file to the given filename, listing all visible labels and exported numeric constants. Labels output their bank and address, numeric constants output their value, following <a href="https://rgbds.gbdev.io/sym/">this specification</a>. Several external programs can use this information, for example to help debugging ROMs.</dd> 
<dt><code>-O</code> <var>overlay_file</var>, <code>--overlay</code> <var>overlay_file</var></dt> 
<dd>If specified, sections will be overlaid &quot;on top&quot; of the ROM image <var>overlay_file</var>: empty space between sections will be filled by the corresponding bytes from <var>overlay_file</var>. This is useful to patch an existing ROM. Note that all sections must be fixed (forced bank <b>and</b> address)!</dd> 
<dt><code>-o</code> <var>out_file</var>, <code>--output</code> <var>out_file</var></dt> 
<dd>Write the ROM image to the given file.</dd> 
<dt><code>-p</code> <var>pad_value</var>, <code>--pad</code> <var>pad_value</var></dt> 
<dd>When inserting padding between sections, pad with this value. The default is 0.</dd> 
<dt><code>-S</code> <var>spec</var>, <code>--scramble</code> <var>spec</var></dt> 
<dd>Enables a different “scrambling” algorithm for placing sections. See Scrambling algorithm below for an explanation and a description of <var>spec</var>.</dd> 
<dt><code>-t</code>, <code>--tiny</code></dt> 
<dd>Expand the ROM0 section size from 16 KiB to the full 32 KiB assigned to ROM. ROMX sections that are fixed to a bank other than 1 become errors, other ROMX sections are treated as ROM0. Useful for ROMs that fit in 32 KiB.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print the version of the program and exit.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Be verbose. The verbosity level is increased by one each time the flag is specified, with each level including the previous: <ol> <li>Print the <code>rgblink</code> configuration before taking actions.</li> <li>Print a notice before significant actions.</li> <li>Print some of the actions' intermediate results.</li> <li>Print some internal debug information.</li> <li>Print detailed internal information.</li> </ol> The verbosity level does not go past 6. <p>Note that verbose output is only intended to be consumed by humans, and may change without notice between RGBDS releases; relying on those for scripts is not advised.</p> </dd> 
<dt><code>-W</code> <var>warning</var>, <code>--warning</code> <var>warning</var></dt> 
<dd>Set warning flag <var>warning</var>. A warning message will be printed if <var>warning</var> is an unknown warning flag. See the DIAGNOSTICS section for a list of warnings.</dd> 
<dt><code>-w</code>, <code>--wramx</code></dt> 
<dd>Expand the WRAM0 section size from 4 KiB to the full 8 KiB assigned to WRAM. WRAMX sections that are fixed to a bank other than 1 become errors, other WRAMX sections are treated as WRAM0.</dd> 
<dt><code>-x</code>, <code>--nopad</code></dt> 
<dd>Disables padding the end of the final file. This option automatically enables <code>-t</code>. You can use this to make binary files that are not a ROM. When making a ROM, note that not using this is not a replacement for rgbfix(1)'s <code>-p</code> option!</dd> 
<dt>@<var>at_file</var></dt> 
<dd>Read more options and arguments from a file, as if its contents were given on the command line. Arguments are separated by whitespace or newlines. Lines starting with a hash sign (‘<code>#</code>’) are considered comments and ignored. <p>No shell processing is performed, such as wildcard or variable expansion. There is no support for escaping or quoting whitespace to be included in arguments. The standard ‘<code>--</code>’ to stop option processing also disables at-file processing. Note that while ‘<code>--</code>’ can be used <i>inside</i> an at-file, it only disables option processing within that at-file, and processing continues in the parent scope.</p> </dd>
</dl> <h3>Scrambling algorithm</h3>
<p>The default section placement algorithm tries to place sections into as few banks as possible. (It turns out that section placement is an NP-complete problem known as &quot;bin packing&quot;, so <code>rgblink</code> does not attempt to find the optimal solution, but instead uses a &quot;first-fit&quot; heuristic to find a good one in a reasonable amount of time.) There are no guarantees about where this algorithm will place sections, apart from the bank, address, and alignment constraints manually specified for the sections.</p>
<p>“Scrambling” instead places sections into a given pool of banks, trying to minimize the number of sections sharing a given bank. This is useful to catch broken bank assumptions, such as expecting two different sections to land in the same bank (that is not guaranteed unless both are manually assigned the same bank number). There are still no guarantees about where this algorithm will place sections, apart from the bank pool size and any manually specified section constraints.</p>
<p>A scrambling spec is a comma-separated list of region specs. A trailing comma is allowed, as well as whitespace between all specs and their components. Each region spec has the following form:</p>
<p><var>region</var>[=<var>size</var>]</p><p><var>region</var> specifies the section type, and <var>size</var> specifies the number of banks in the pool for that section type. <var>region</var> must be one of the following (case-insensitive), while <var>size</var> must be a positive decimal integer between 1 and the corresponding maximum. Certain regions allow omitting the size, in which case it defaults to its maximum value.</p><table> <tr> <td>Region name</td> <td>Max size</td> <td>Size optional</td> </tr> <tr> <td><code>romx</code></td> <td>65535</td> <td>No</td> </tr> <tr> <td><code>sram</code></td> <td>255</td> <td>No</td> </tr> <tr> <td><code>wramx</code></td> <td>7</td> <td>Yes</td> </tr>
</table>
<p>A <var>size</var> of 0 disables scrambling for that region.</p>
<p>For example, ‘<code>romx=64,wramx,sram=4</code>’ will scramble <code>ROMX</code> sections among ROM banks 1 to 64, <code>WRAMX</code> sections among RAM banks 1 to 7, and <code>SRAM</code> sections among SRAM banks 0 to 3.</p>
<p>Later region specs override earlier ones; for example, ‘<code>romx=42, Romx=0</code>’ disables scrambling for <code>romx</code>.</p>
<p><code>wramx</code> scrambling is silently ignored if <code>-w</code> is passed (including if implied by <code>-d</code>), as <code>WRAMX</code> sections will be treated as <code>WRAM0</code>.</p> <h2>DIAGNOSTICS</h2>
<p>Warnings are diagnostic messages that indicate possibly erroneous behavior that does not necessarily compromise the linking process. The following options alter the way warnings are processed.</p>
<dl> 
<dt><code>-Werror</code></dt> 
<dd>Make all warnings into errors. This can be negated as <code>-Wno-error</code> to prevent turning all warnings into errors.</dd> 
<dt><code>-Werror=</code></dt> 
<dd>Make the specified warning or meta warning into an error. A warning's name is appended (example: <code>-Werror=obsolete</code>), and this warning is implicitly enabled and turned into an error. This can be negated as <code>-Wno-error=</code> to prevent turning a specified warning into an error, even if <code>-Werror</code> is in effect.</dd>
</dl>
<p>The following warnings are “meta” warnings, that enable a collection of other warnings. If a specific warning is toggled via a meta flag and a specific one, the more specific one takes priority. The position on the command-line acts as a tie breaker, the last one taking effect.</p>
<dl> 
<dt><code>-Wall</code></dt> 
<dd>This enables warnings that are likely to indicate an error or undesired behavior, and that can easily be fixed.</dd> 
<dt><code>-Weverything</code></dt> 
<dd>Enables literally every warning.</dd>
</dl>
<p>The following warnings are actual warning flags; with each description, the corresponding warning flag is included. Note that each of these flags also has a negation (for example, <code>-Wobsolete</code> enables the warning that <code>-Wno-obsolete</code> disables; and <code>-Wall</code> enables every warning that <code>-Wno-all</code> disables). Only the non-default flag is listed here. Ignoring the “no-” prefix, entries are listed alphabetically.</p>
<dl> 
<dt><code>-Wno-assert</code></dt> 
<dd>Warn when <code>WARN</code>-type assertions fail. (See “Aborting the assembly process” in rgbasm(5) for <code>ASSERT</code>).</dd> 
<dt><code>-Wdiv</code></dt> 
<dd>Warn when dividing the smallest negative integer (-2**31) by -1, which yields itself due to integer overflow. This warning is enabled by <code>-Wall</code>.</dd> 
<dt><code>-Wno-large-constant</code></dt> 
<dd>Warn when a constant too large to fit in a signed 32-bit integer is encountered.</dd> 
<dt><code>-Wno-obsolete</code></dt> 
<dd>Warn when obsolete features are encountered, which have been deprecated and may later be removed.</dd> 
<dt><code>-Wshift</code></dt> 
<dd>Warn when shifting right a negative value. Use a division by 2**N instead. This warning is enabled by <code>-Wall</code>.</dd> 
<dt><code>-Wshift-amount</code></dt> 
<dd>Warn when a shift's operand is negative or greater than 32. This warning is enabled by <code>-Wall</code>.</dd> 
<dt><code>-Wtruncation=</code></dt> 
<dd>Warn when an implicit truncation (for example, <code>db</code> to an 8-bit value) loses some bits. <code>-Wtruncation=0</code> or <code>-Wno-truncation</code> disables this warning. <code>-Wtruncation=1</code> or just <code>-Wtruncation</code> warns when an N-bit value is 2**N or greater, or less than -2**N. <code>-Wtruncation=2</code> also warns when an N-bit value is less than -2**(N-1), which will not fit in two's complement encoding.</dd>
</dl> <h2>EXAMPLES</h2>
<p>All you need for a basic ROM is an object file, which can be made into a ROM image like so:</p>

<p><code>$ rgblink -o bar.gb foo.o</code></p>
<p>The resulting <var>bar.gb</var> will not have correct checksums (unless you put them in the assembly source). You should use rgbfix(1) to fix these so that the program will actually run in a Game Boy:</p>

<p><code>$ rgbfix -v bar.gb</code></p>
<p>Here is a more complete example:</p>

<p><code>$ rgblink -o bin/game.gb -n bin/game.sym -p 0xFF obj/title.o obj/engine.o</code></p> <h2>BUGS</h2>
<p>Please report bugs or mistakes in this documentation on <a href="https://github.com/gbdev/rgbds/issues">GitHub</a>.</p> <h2>SEE ALSO</h2>
<p>rgbasm(1), rgblink(5), rgbfix(1), rgbgfx(1), gbz80(7), rgbds(5), rgbds(7)</p> <h2>HISTORY</h2>
<p><code>rgblink</code> was originally written by Carsten Sørensen as part of the ASMotor package, and was later repackaged in RGBDS by Justin Lloyd. It is now maintained by a number of contributors at <a href="https://github.com/gbdev/rgbds">https://github.com/gbdev/rgbds</a>.</p>
