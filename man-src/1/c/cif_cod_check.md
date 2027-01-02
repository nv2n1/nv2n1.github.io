---
title: "cif_cod_check(1)"
name: "cif_cod_check"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_cod_check/"
description: "cif_cod_check – parse a CIF file, check if certain data values match COD requirements and IUCr data validation criteria (Version: 2000.06.09, https://www.iucr.org/__data/iucr/ftp/pub/dvntests or..."
---

<p>cif_cod_check – parse a CIF file, check if certain data values match COD requirements and IUCr data validation criteria (Version: 2000.06.09, https://www.iucr.org/__data/iucr/ftp/pub/dvntests or ftp://ftp.iucr.org/pub/dvntests)</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_cod_check --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Parse a CIF file, check if certain data values match COD requirements and IUCr data validation criteria (Version: 2000.06.09, https://www.iucr.org/__data/iucr/ftp/pub/dvntests or ftp://ftp.iucr.org/pub/dvntests)</p>
 <h2>OPTIONS</h2><p> -c, --always-continue <br/> Continue processing and return successful return status <br/> even if errors are diagnosed.</p>
<p> <br/> -c-, --always-die <br/> Stop and return error status if errors are diagnosed.</p>
<p> <br/> --continue-on-errors <br/> Do not terminate script if errors are raised.</p>
<p> <br/> --die-on-errors <br/> Terminate script immediately if errors are raised <br/> (default).</p>
<p> <br/> --continue-on-warnings <br/> Do not terminate script if warnings are raised (default).</p>
<p> <br/> --die-on-warnings <br/> Terminate script immediately if warnings are raised.</p>
<p> <br/> --continue-on-notes <br/> Do not terminate script if notes are raised (default).</p>
<p> <br/> --die-on-notes <br/> Terminate script immediately if notes are raised.</p>
<p> <br/> --use-perl-parser <br/> Use Perl parser for CIF parsing.</p>
<p> <br/> --use-c-parser <br/> Use Perl &amp; C parser for CIF parsing (default).</p>
<p> <br/> --cif-input <br/> Use CIF format for input (default).</p>
<p> <br/> --json-input <br/> Use JSON format for input.</p>
<p>For every --check-xyz option, there are the following corresponding related options:</p>
<p> <br/> --check-only-xyz <br/> Switch off any other checks and check ONLY xyz <br/> (the last option on the command line wins).</p>

<p> <br/> --no-check-xyz, --do-not-check-xyz, --dont-check-xyz <br/> Switch off checks of xyz condition.</p>
<p>The check options are:</p>

<p> <br/> --check-authors <br/> Check if the author names comply with the COD name <br/> syntax requirements. Default.</p>

<p> <br/> --check-bibliography <br/> Check if the bibliographical information referring to <br/> the original source is present in the file. Default.</p>

<p> <br/> --require-only-doi <br/> Treat the presence of the DOI as sufficient bibliographic <br/> information.</p>
<p> <br/> --require-full-bibliography <br/> Require a more detailed set of bibliographic information <br/> containing items such as publication journal, year, <br/> volume, page numbers, etc. Default.</p>

<p> <br/> --check-chemical-formula-sum <br/> Check if the summary chemical formula complies with <br/> the chemical formula syntax requirements. This check <br/> uses a simple syntax that does not take into account <br/> things such as chemical element types, chemical element <br/> order, etc. Default.</p>

<p> <br/> --check-pd-block-relations <br/> Check if the relations between powder diffractogram <br/> and phase data blocks are properly described. Default.</p>

<p> <br/> --check-spacegroup-info</p>

<p> <br/> --check-operators, --check-symmetry-operators</p>

<p> <br/> --check-unit-cell</p>

<p> <br/> --check-symmetry</p>

<p> <br/> --check-simultaneous-presence <br/> Check if data items from a certain data item grouping <br/> (e.g. atomic coordinates, anisotropic displacement <br/> parameters, etc.) are all simultaneously present in <br/> a data block. Missing data items are reported only <br/> if at least one data item from the grouping is already <br/> present in the data block. Default.</p>

<p> <br/> --check-limits</p>

<p> <br/> --print-limits</p>

<p> <br/> --add-limits limits.lst</p>

<p> <br/> --limits-file limits.lst</p>

<p> <br/> --reset-limits</p>

<p> <br/> --check-adp-presence <br/> Check if each data block contains the atomic <br/> displacement parameters. The check may optionally <br/> be applied only to data files that were published after <br/> a certain year (see --max-year-adp-presence-is-optional). <br/> Default.</p>
<p> <br/> --max-year-adp-presence-is-optional 1969 <br/> Check the presence of atomic displacement parameters <br/> only in data files published after the specified year. <br/> Modifies the behaviour of --check-adp-presence. <br/> Use --no-max-year-adp-presence-is-optional to <br/> override this option. Default: 1969.</p>
<p> <br/> --no-max-year-adp-presence-is-optional <br/> Check the presence of atomic displacement parameters <br/> in all data files regardless of the publication year. <br/> Modifies the behaviour of --check-adp-presence.</p>

<p> <br/> --check-temperature-factors <br/> Alias of the --check-adp-presence option. <br/> Deprecated.</p>
<p> <br/> --max-year-temperature-factors-optional 1969 <br/> Alias of the --max-year-adp-presence-is-optional option. <br/> Deprecated.</p>
<p> <br/> --no-max-year-temperature-factors-optional <br/> Alias of the --no-max-year-adp-presence-is-optional option. <br/> Deprecated.</p>

<p> <br/> --check-shelx-checksums <br/> Validate the checksums of embedded SHELX files. <br/> Default.</p>

<p> <br/> --check-embedded-file-integrity</p>

<p> <br/> --check-z</p>

<p> <br/> --check-disorder</p>

<p> <br/> --check-unquoted-strings <br/> Check if unquoted strings start or end with unusual <br/> characters such as &quot;;&quot; or &quot;'&quot;. The presence of such <br/> features is a likely indication of an incorrectly <br/> formatted multi-line text field or a quoted string. <br/> Disabled by default.</p>

<p> <br/> --check-all <br/> Enable all available checks.</p>
<p> <br/> --check-none, --dont-check-any,</p>
<p> <br/> --do-not-check-any, --no-check-any <br/> Disable all available checks.</p>

<p> <br/> --help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p> <br/> --version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_cod_check bugs using e-mail: cod-bugs@ibt.lt</p>
