---
title: "pmempool-sync(1)"
name: "pmempool-sync"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmempool-sync/"
description: "pmempool-sync – Synchronize replicas or their parts within a pool set."
---

<p><b>pmempool-sync</b> - Synchronize replicas or their parts within a pool set.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>pmempool sync [options] &lt;poolset_file&gt;
    </pre> </dd>
</dl><p>NOTE: Only the pool set file used to create the pool should be used for syncing the pool.</p><h2>NOTE</h2> <p>NOTICE: The <b>libpmemblk</b> and <b>libpmemlog</b> libraries are deprecated since PMDK 1.13.0 release.</p> <h2>DESCRIPTION</h2>
<p>The <b>pmempool sync</b> command synchronizes data between replicas within a pool set. It checks if metadata of all replicas in a pool set are consistent, i.e. all parts are healthy, and if any of them is not, the corrupted or missing parts are recreated and filled with data from one of the healthy replicas. Currently synchronizing data is allowed only for <b>pmemobj</b> pools (see <b>libpmemobj</b>(7)).</p>
<p>If a pool set has the option <i>SINGLEHDR</i> or <i>NOHDRS</i> (see <b><a href="/docs/linux/man/5-poolset/">poolset</a></b>(5)), <b>pmempool sync</b> command has limited capability of checking its metadata. This is due to limited or no, respectively, internal metadata at the beginning of pool set parts in every replica when either of the options is used. In that cases, only missing parts or the ones which cannot be opened are recreated.</p> <h3>Available options:</h3>
<dl> 
<dt><b></b><b>-b, --bad-blocks</b><b></b></dt> 
<dd>Fix bad blocks - it causes creating or reading special recovery files. When bad blocks are detected, special recovery files have to be created in order to fix them safely. A separate recovery file is created for each part of the pool. The recovery files are created in the same directory where the poolset file is located using the following name pattern: &lt;poolset-file-name&gt; _r &lt;replica-number&gt; _p &lt;part-number&gt; _badblocks.txt These recovery files are automatically removed if the sync operation finishes successfully.</dd>
</dl> <p>If the last sync operation was interrupted and not finished correctly (eg. the application crashed) and the bad blocks fixing procedure was in progress, the bad block recovery files may be left over. In such case bad blocks might have been cleared and zeroed, but the correct data from these blocks was not recovered (not copied from a healthy replica), so the recovery files MUST NOT be deleted manually, because it would cause a data loss. Pmempool-sync should be run again with the `-b' option set. It will finish the previously interrupted sync operation and copy correct data to zeroed bad blocks using the left-over bad block recovery files (the bad blocks will be read from the saved recovery files). Pmempool will delete the recovery files automatically at the end of the sync operation.</p>
<p>Using this option may have limitations depending on the operating system. For details see description of the CHECK_BAD_BLOCKS feature in <b>pmempool-feature</b>(1).</p> <dl> 
<dt><b></b><b>-d, --dry-run</b><b></b></dt> 
<dd>Enable dry run mode. In this mode no changes are applied, only check for viability of synchronization.</dd> 
<dt><b></b><b>-v, --verbose</b><b></b></dt> 
<dd>Increase verbosity level.</dd> 
<dt><b></b><b>-h, --help</b><b></b></dt> 
<dd>Display help message and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmempool/">pmempool</a>(1)</b>, <b>libpmemblk(7)</b>, <b>libpmemlog(7)</b>, <b>libpmempool(7)</b> and <b>&lt;https://pmem.io&gt;</b></p>
