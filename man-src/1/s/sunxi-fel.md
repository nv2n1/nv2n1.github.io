---
title: "sunxi-fel(1)"
name: "sunxi-fel"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sunxi-fel/"
description: "sunxi-fel – controlling USB BootROM protocol for Allwinner CPUs"
---

<p>sunxi-fel – controlling USB BootROM protocol for Allwinner CPUs</p> <h2>SYNOPSIS</h2>
<pre><code>sunxi-fel [OPTIONS] COMMAND [ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>sunxi-fel is a script interface for USB communication with the BootROM of Allwinner CPUs.</p>
<p>On explicit request (typically by pressing a button often labeled &quot;uboot&quot; or &quot;recovery&quot;), or when all other booting methods fail, the CPU's early ROM code enters the so called FEL mode, where it will wait for USB commands sent by some host to the Allwinner CPU's USB OTG interface. sunxi-fel implements this FEL protocol and communicates with the ROM code, to download or upload data and to start code execution.</p>
<p>Besides simply allowing to write to or to read from device memory, sunxi-fel also helps with more complex things, which involve uploading code, executing it and then returning to FEL mode, to allow further data transfer or inspection. In particular it supports loading and executing U-Boot, including the primary SPL stage.</p> <h2>OPTIONS</h2>
<p>Those options affect general execution and should be put first, before any actual commands.</p>
<p><b>-h, --help</b></p>
<p>Print a help message and exit.</p>
<p><b>-v, --verbose</b></p>
<p>Enable verbose logging.</p>
<p><b>-p, --progress</b></p>
<p>&quot;write&quot; transfers show a progress bar.</p>
<p><b>-l, --list</b></p>
<p>Enumerate all (USB) FEL devices and exit.</p>
<p><b>--list-socs</b></p>
<p>Print a list of all supported SoCs and exit.</p>
<p><b>-d, --dev bus:devnum</b></p>
<p>Use specific USB bus and device number</p>
<p><b>--sid SID</b></p>
<p>Select a device by its SID key (exact match). The SID key of a particular device can be queried using the &quot;sid&quot; command.</p> <h2>SUNXI-FEL COMMANDS</h2>
<p>sunxi-fel can take several commands, each followed by their parameters, and will execute them in order. The only exception is the &quot;uboot&quot; command, which will delay launching U-Boot until all other commands have been executed.</p>
<p>Please note that accessing any part of the DRAM will not work until the DRAM controller has been initialized. This can be achieved by uploading and executing a suitable U-Boot SPL image, using the &quot;spl&quot; command. Trying to access DRAM before that will most likely hang.</p>
<p>Any numbers given as parameters to those commands can be prefixed with &quot;0x&quot; to denote hexadecimal notation or &quot;0&quot; to start an octal number. They are interpretated as decimal numbers otherwise.</p>
<p><b>spl &lt;filename&gt;</b></p>
<p>Load and execute U-Boot SPL.</p><p>Upload the given binary file to the appropriate SRAM location, carefully moving the FEL stack out of the way in the process. The binary is then executed. When it returns, the FEL stack is restored and execution is transferred back to the BootROM's FEL routine.</p>
<p>If the file additionally contains a main U-Boot binary (u-boot-sunxi-with-spl.bin), this command also transfers that to memory, using the load address stored in the image file, but won't execute it.</p> <p><b>uboot &lt;u-boot-sunxi-with-spl.bin&gt;</b></p>
<p>like &quot;spl&quot;, but actually starts U-Boot. U-Boot execution will take place when the fel utility exits. This allows combining &quot;uboot&quot; with further &quot;write&quot; commands, to transfer other files possibly needed for the boot.</p>
<p><b>hex[dump] &lt;address&gt; &lt;length&gt;</b></p>
<p>Hexadecimal memory dump. Dumps &lt;length&gt; bytes of the memory region starting at &lt;address&gt;. The context will be displayed as a hexdump, suitable for human inspection.</p>
<p><b>dump &lt;address&gt; &lt;length&gt;</b></p>
<p>Binary memory dump. Dumps &lt;length&gt; bytes of the memory region starting at &lt;address&gt;. The context will be dumped &quot;as is&quot; to the standard output, so it can be redirected to a file and processed as binary data.</p>
<p><b>exe[cute] &lt;address&gt;</b></p>
<p>Start executing code at &lt;address&gt; in memory on the device.</p>
<p><b>reset64 &lt;address&gt;</b></p>
<p>Request a warm reset of the core, starting execution in the 64-bit AArch64 execution state, at &lt;address&gt;.</p>
<p><b>wdreset</b></p>
<p>Reset the device by triggering the watchdog with the shortest possible period. This will reset the whole SoC, including all on-SoC peripherals, but might not affect on-board devices like PMICs or PHYs.</p>
<p><b>memmove &lt;dest&gt; &lt;source&gt; &lt;size&gt;</b></p>
<p>Copy &lt;size&gt; bytes within device memory, from &lt;source&gt; to &lt;dest&gt;.</p>
<p><b>readl &lt;address&gt;</b></p>
<p>Read a 32-bit value from device memory at &lt;address&gt;. The value will be output as a hexadecimal number, prefixed with &quot;0x&quot;. The address needs to be 4-byte aligned.</p>
<p><b>writel &lt;address&gt; &lt;value&gt;</b></p>
<p>Write the given 32-bit &lt;value&gt; to device memory at &lt;address&gt;.</p>
<p><b>read &lt;address&gt; &lt;length&gt; &lt;file&gt;</b></p>
<p>Write memory contents into file. Reads &lt;length&gt; bytes from memory at &lt;address&gt; and writes the content into &lt;file&gt;.</p>
<p><b>write &lt;address&gt; &lt;file&gt;</b></p>
<p>Store file contents into memory. Writes the entire content of &lt;file&gt; into memory at &lt;address&gt;.</p>
<p><b>write-with-progress &lt;addr&gt; &lt;file&gt;</b></p>
<p>Display a textual progress bar while writing to the device. Same as &quot;write&quot; with the &quot;-p&quot; parameter.</p>
<p><b>write-with-gauge &lt;addr&gt; &lt;file&gt;</b></p>
<p>Same as write, but write the progress in percentages to the standard output. This can be piped to any &quot;dialog&quot; compatible program, when using the --gauge widget.</p>
<p><b>write-with-xgauge &lt;addr&gt; &lt;file&gt;</b></p>
<p>Same as write-with-gauge, but with extended gauge output. This can be piped to any &quot;dialog&quot; compatible program, using the --gauge widget. Aside from updating the current progress in percents, it also updates the number of bytes written and gives an estimated time to completion.</p>
<p><b>multi[write] # &lt;addr&gt; &lt;file&gt; ...</b></p>
<p>Like &quot;write-with-progress&quot;, but with multiple load adddresses and files, all sharing the same progress bar.</p>
<p><b>multi[write]-with-gauge ...</b></p>
<p>Like &quot;write-with-gauge&quot;, but with multiple load adddresses and files, all sharing the same progress bar.</p>
<p><b>multi[write]-with-xgauge ...</b></p>
<p>Like &quot;write-with-xgauge&quot;, but with multiple load adddresses and files, all sharing the same progress bar.</p>
<p><b>echo-gauge some text</b></p>
<p>Update prompt/caption for gauge output. This outputs a command to be interpreted by &quot;dialog&quot; to change the caption text.</p>
<p><b>ver[sion]</b></p>
<p>Show the BROM version. This prints some static data, among other things containing the detected SoC. Can be used to verify a FEL connection is working.</p>
<p><b>sid</b></p>
<p>Retrieve and output the 128-bit SID key. This key contains some form of serial number, which should be unique to each chip (although there have been reports of same SIDs for particular batches of chips).</p>
<p><b>sid-registers</b></p>
<p>As the &quot;sid&quot; command above, but use the alternative MMIO register access method on the device. There are SoCs that require this method due to bugs in the SID implementation, those known will automatically choose this workaround when using the &quot;sid&quot; command. This command here is to test new SoCs for compliance.</p>
<p><b>sid-dump</b></p>
<p>Read the entire SID eFuses array and dump its content. For SoCs with a known eFuses layout, this will annotate the known regions.</p>
<p><b>clear &lt;address&gt; &lt;length&gt;</b></p>
<p>Clear &lt;length&gt; bytes of memory starting at &lt;address&gt; (filling with zeroes).</p>
<p><b>fill &lt;address&gt; &lt;length&gt; &lt;value&gt;</b></p>
<p>Fills &lt;length&gt; bytes of memory starting at &lt;address&gt; with the byte &lt;value&gt;.</p>
<p><b>spiflash-info</b></p>
<p>Retrieves basic information about a SPI flash chip attached to the SPI0 pins. This is using the same method as the BootROM does, to accesses the same storage that the device could boot from.</p><p>Prints the manufacturer of the flash chip and its capacity. Should also be used to detect the presence of a SPI flash chip.</p> <p><b>spiflash-read &lt;addr&gt; &lt;length&gt; &lt;file&gt;</b></p>
<p>Reads &lt;length&gt; bytes starting from offset &lt;addr&gt; of a SPI flash chip, storing the result into &lt;file&gt;.</p>
<p><b>spiflash-write &lt;addr&gt; &lt;file&gt;</b></p>
<p>Reads &lt;file&gt; and stores its content in the SPI flash, starting at offset &lt;addr&gt;.</p> <h2>EXAMPLES</h2>
<p><b>$</b> sunxi-fel -v -p ver</p>

<p><b>$</b> sunxi-fel uboot u-boot-sunxi-with-spl.bin</p>

<p><b>$</b> sunxi-fel -v -p spl sunxi-spl.bin write 0x44000 bl31.bin write 0x4a000000 u-boot.bin reset64 0x44000</p> <h2>AUTHOR</h2>
<p>Andre Przywara &lt;osp@andrep.de&gt;</p>
