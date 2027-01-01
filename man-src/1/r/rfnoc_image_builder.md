---
title: "rfnoc_image_builder(1)"
name: "rfnoc_image_builder"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rfnoc_image_builder/"
description: "rfnoc_image_builder – Build UHD image using RFNoC blocks."
---

<p>rfnoc_image_builder – Build UHD image using RFNoC blocks.</p> <h2>USAGE</h2>
<p>rfnoc_image_builder [-h] (<b>-y</b> YAML_CONFIG | <b>-r</b> GRC_CONFIG) [-C BASE_DIR] [-F FPGA_DIR] [-B BUILD_DIR] [-O BUILD_OUTPUT_DIR] [-E BUILD_IP_DIR] [-o IMAGE_CORE_OUTPUT] [-I INCLUDE_DIR] [-b GRC_BLOCKS] [-l LOG_LEVEL] [-R] [-G] [-W] [-S SECURE_CORE] [-K SECURE_KEY] [-d DEVICE] [-n IMAGE_CORE_NAME] [-t TARGET] [-g] [-Y] [--CHECK] [-s] [-P] [-j JOBS] [-c] [-p VIVADO_PATH] [-H] [-D] [--color {never,auto,always}]</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show a help message and exit</dd> 
<dt><b>-y</b> YAML_CONFIG, <b>--yaml-config</b> YAML_CONFIG</dt> 
<dd>Path to YAML configuration file (image core file). Either this option or <b>--grc-config</b> is required.</dd> 
<dt><b>-r</b> GRC_CONFIG, <b>--grc-config</b> GRC_CONFIG</dt> 
<dd>Path to .grc file to generate config from</dd> 
<dt><b>-C</b> BASE_DIR, --base-dir BASE_DIR</dt> 
<dd>Path to the base directory. Defaults to the current directory.</dd> 
<dt><b>-F</b> FPGA_DIR, <b>--fpga-dir</b> FPGA_DIR</dt> 
<dd>Path to directory for the FPGA source tree. Defaults to the FPGA source tree of the current repo.</dd> 
<dt><b>-B</b> BUILD_DIR, <b>--build-dir</b> BUILD_DIR</dt> 
<dd>Path to directory where the image core and and build artifacts will be generated. Defaults to &quot;build-&lt;image-core-name&gt;&quot; in the base directory.</dd> 
<dt><b>-O</b> BUILD_OUTPUT_DIR, <b>--build-output-dir</b> BUILD_OUTPUT_DIR</dt> 
<dd>Path to directory for final FPGA build outputs. Defaults to &quot;build&quot; in the base directory.</dd> 
<dt><b>-E</b> BUILD_IP_DIR, <b>--build-ip-dir</b> BUILD_IP_DIR</dt> 
<dd>Path to directory for IP build artifacts. Defaults to &quot;build-ip&quot; in the base directory.</dd> 
<dt><b>-o</b> IMAGE_CORE_OUTPUT, <b>--image-core-output</b> IMAGE_CORE_OUTPUT</dt> 
<dd>DEPRECATED! This has been replaced by <b>--build-dir</b>.</dd> 
<dt><b>-x</b> ROUTER_HEX_OUTPUT, <b>--router-hex-output</b> ROUTER_HEX_OUTPUT</dt> 
<dd>DEPRECATED! This option will be ignored.</dd> 
<dt><b>-I</b> INCLUDE_DIR, <b>--include-dir</b> INCLUDE_DIR</dt> 
<dd>Path to directory of the RFNoC Out-of-Tree module</dd> 
<dt><b>-b</b> GRC_BLOCKS, <b>--grc-blocks</b> GRC_BLOCKS</dt> 
<dd>Path to directory of GRC block descriptions (needed for <b>--grc-config</b> only)</dd> 
<dt><b>-l</b> LOG_LEVEL, <b>--log-level</b> LOG_LEVEL</dt> 
<dd>Adjust log level</dd> 
<dt><b>-R</b>, <b>--reuse</b></dt> 
<dd>Reuse existing files (do not regenerate image core).</dd> 
<dt><b>-G</b>, <b>--generate-only</b></dt> 
<dd>Just generate files without building the FPGA</dd> 
<dt><b>-W</b>, <b>--ignore-warnings</b></dt> 
<dd>Run build even when there are warnings in the build process.</dd> 
<dt><b>-S</b> SECURE_CORE, <b>--secure-core</b> SECURE_CORE</dt> 
<dd>Build a secure image core instead of a bitfile. This argument provides the name of the generated YAML.</dd> 
<dt><b>-K</b> SECURE_KEY, <b>--secure-key</b> SECURE_KEY</dt> 
<dd>Path to encryption key file to use for secure core.</dd> 
<dt><b>-d</b> DEVICE, <b>--device</b> DEVICE</dt> 
<dd>Device to be programmed [x300, x310, e310, e320, n300, n310, n320, x410, x440]. Needs to be specified either here, or in the configuration file.</dd> 
<dt><b>-n</b> IMAGE_CORE_NAME, <b>--image-core-name</b> IMAGE_CORE_NAME, <b>--image_core_name</b> IMAGE_CORE_NAME</dt> 
<dd>Name to use for the RFNoC image core. Defaults to name of the image core YML file, without the extension.</dd> 
<dt><b>-t</b> TARGET, <b>--target</b> TARGET</dt> 
<dd>Build target (e.g. X310_HG, N320_XG, ...). Needs to be specified either here, on the configuration file.</dd> 
<dt><b>-g</b>, <b>--GUI</b></dt> 
<dd>Open Vivado GUI during the FPGA building process.</dd> 
<dt><b>-Y</b>, <b>--SYNTH</b></dt> 
<dd>Stop the FPGA build process after Synthesis.</dd> 
<dt><b>-C</b>, <b>--CHECK</b></dt> 
<dd>Run elaboration only to check HDL syntax.</dd> 
<dt><b>-s</b>, <b>--save-project</b></dt> 
<dd>Save Vivado project to disk.</dd> 
<dt><b>-P</b>, <b>--ip-only</b></dt> 
<dd>Build only the required IPs.</dd> 
<dt><b>-j</b> JOBS, <b>--jobs</b> JOBS</dt> 
<dd>Number of parallel jobs to use with make.</dd> 
<dt><b>-c</b>, <b>--clean-all</b></dt> 
<dd>Cleans the IP before a new build.</dd> 
<dt><b>-p</b> VIVADO_PATH, <b>--vivado-path</b> VIVADO_PATH</dt> 
<dd>Path to the base install for Xilinx Vivado if not in default location (e.g., /tools/Xilinx/Vivado).</dd> 
<dt><b>-H</b>, <b>--no-hash</b></dt> 
<dd>Do not include source YAML hash in the generated source code.</dd> 
<dt><b>-D</b>, <b>--no-date</b></dt> 
<dd>Do not include date or time in the generated source code.</dd> 
<dt><b>--color</b> {never,auto,always}</dt> 
<dd>Enable colorful output. When set to 'auto' will only show color output in TTY environments (e.g., interactive shells).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This tool takes a YAML configuration file and generates an FPGA bitfile that can be used with an RFNoC-capable UHD device. The YAML configuration file describes the RFNoC blocks that are to be included in the FPGA image, along with the connections between the blocks, and any additional configuration that is required for the blocks.</p> <h2>SEE ALSO</h2>
<p>UHD documentation: <b>https://uhd.readthedocs.io/</b></p>
<p>Other UHD programs:</p>
<p><a href="/docs/linux/man/1-uhd_cal_tx_dc_offset/">uhd_cal_tx_dc_offset</a>(1) <a href="/docs/linux/man/1-uhd_cal_rx_iq_balance/">uhd_cal_rx_iq_balance</a>(1) <a href="/docs/linux/man/1-uhd_images_downloader/">uhd_images_downloader</a>(1) uhd_config_info(1) <a href="/docs/linux/man/1-uhd_find_devices/">uhd_find_devices</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2020 Ettus Research LLC</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
