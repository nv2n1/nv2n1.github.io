---
title: "MARC::Lint::CodeData(3)"
name: "marc-lint-codedata"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-lint-codedata/"
description: "MARC::Lint::CodeData – Contains codes from the MARC code lists for Geographic Areas, Languages, and Countries."
---

<p>MARC::Lint::CodeData -- Contains codes from the MARC code lists for Geographic Areas, Languages, and Countries.</p> <h2>DESCRIPTION</h2>
<p>Code data is used for validating fields 008, 040, 041, and 043.</p>
<p>Also, sources for subfield 2 in 600-651 and 655.</p>
<p>Stores codes in hashes, %MARC::Lint::CodeData::[name].</p>
<p>Note: According to the official MARC documentation, Sears is not a valid 655 term. The code data below treats it as valid, in anticipation of a change in the official documentation.</p> <h2>SYNOPSIS</h2>
<pre><code>use MARC::Lint::CodeData;
#Should provide access to the following: #%MARC::Lint::CodeData::GeogAreaCodes; #%MARC::Lint::CodeData::ObsoleteGeogAreaCodes; #%MARC::Lint::CodeData::LanguageCodes; #%MARC::Lint::CodeData::ObsoleteLanguageCodes; #%MARC::Lint::CodeData::CountryCodes; #%MARC::Lint::CodeData::ObsoleteCountryCodes; #%MARC::Lint::CodeData::Sources600_651; #%MARC::Lint::CodeData::ObsoleteSources600_651; #%MARC::Lint::CodeData::Sources655; #%MARC::Lint::CodeData::ObsoleteSources655;
#or, import specific code list data use MARC::Lint::CodeData qw(%GeogAreaCodes);
my $gac = "n-us---"; my $validgac = 1 if ($GeogAreaCodes{$gac}); print "Geographic Area Code $gac is valid\n" if $validgac;</code></pre><h2>EXPORT</h2>
<p>None by default. @EXPORT_OK: %GeogAreaCodes, %ObsoleteGeogAreaCodes, %LanguageCodes, %ObsoleteLanguageCodes, %CountryCodes, %ObsoleteCountryCodes, %Sources600_651, %ObsoleteSources600_651, %Sources655, %ObsoleteSources655.</p> <h2>TO DO</h2>
<p>Update codes as needed (see &lt;http://www.loc.gov/marc/&gt;).</p>
<p>Add other codes for MARC Code Lists for Relators, Sources, Description Conventions.</p>
<p>Determine what to do about 600-655 codes with indicators (cash, lcsh, lcshac, mesh, nal, and rvm). Currently, these are duplicated in valid and obsolete hashes. Validation routines should probably treat these differently due to large numbers of records using these codes, created before the indicators were allowed.</p>
<p>Determine whether three blank spaces should be in the LanguageCodes (for 008 validation) or not. If it is here, then 041 would be allowed to have three blank spaces as a valid code (though other checks would report the error--spaces at the beginning and ending of a subfield and multiple spaces in a field where such a thing is not allowed).</p>
<p>Update Subject source codes with codes from additional Source lists (see &lt;https://www.loc.gov/standards/sourcelist/subject.html&gt;): <br/> Genre/Form Term and Code Source Codes <br/> Occupation Term Source Codes <br/> Function Term Source Codes <br/> Temporal Term Source Codes <br/> Name and Title Source Codes <br/> Classification Scheme Source Codes <br/> Subject Category Code Source Codes</p> <h3>SEE ALSO</h3>
<p>MARC::Lint</p>
<p>MARC::Lintadditions (for check_040, check_041, check_043 using these codes)</p>
<p>MARC::Errorchecks (for 008 validation using these codes)</p>
<p>&lt;http://www.loc.gov/marc/&gt; for the official code lists.</p>
<p>The following (should be included in the distribution package for this package): countrycodelistclean.pl gaccleanupscript.pl languagecodelistclean.pl The scripts above take the MARC code list ASCII version as input. They output tab-separated codes for updating the data below.</p> <h2>VERSION HISTORY</h2>
<p>Version 1.38: Updated September 5, 2020. <br/> -Added new sources codes from Technical Notice of September 15, 2017 <br/> -Added new sources codes from Technical Notice of October 20, 2017 <br/> -Added new sources codes from Technical Notice of December 01, 2017 <br/> -Added new sources codes from Technical Notice of January 26, 2018 <br/> -Added new sources codes from Technical Notice of March 09, 2018 <br/> -Added new sources codes from Technical Notice of May 25, 2018 <br/> -Added new sources codes from Technical Notice of July 27, 2018 <br/> -Added new sources codes from Technical Notice of August 31, 2018 <br/> -Added new sources codes from Technical Notice of October 12, 2018 <br/> -Added new sources codes from Technical Notice of October 26, 2018 <br/> -Added new sources codes from Technical Notice of March 27, 2019 <br/> -Added new sources codes from Technical Notice of April 19, 2019 <br/> -Added new sources codes from Technical Notice of May 31, 2019 <br/> -Added new sources codes from Technical Notice of August 09, 2019 <br/> -Added new sources codes from Technical Notice of September 13, 2019 <br/> -Added new sources codes from Technical Notice of October 04, 2019 <br/> -Added new sources codes from Technical Notice of October 11, 2019 <br/> -Added new sources codes from Technical Notice of November 1, 2019 <br/> -Added new sources codes from Technical Notice of November 26, 2019 <br/> -Added new sources codes from Technical Notice of December 12, 2019 <br/> -Added new sources codes from Technical Notice of February 21, 2020 <br/> -Added new sources codes from Technical Notice of March 13, 2020 <br/> -Added new sources codes from Technical Notice of May 1, 2020 <br/> -Added new sources codes from Technical Notice of June 26, 2020 <br/> -Added new sources codes from Technical Notice of July 28, 2020</p>
<p>Version 1.37: Updated August 2, 2017.</p>

<pre> -Added new sources codes from Technical Notice of February 19, 2016
 -Added new sources codes from Technical Notice of February 26, 2016
 -Added new sources codes from Technical Notice of April 8, 2016
 -Added new sources codes from Technical Notice of July 29, 2016
 -Added new sources codes from Technical Notice of September 16, 2016
 -Added new sources codes from Technical Notice of November 2, 2016
 -Added new sources codes from Technical Notice of December 2, 2016
 -Added new sources codes from Technical Notice of February 17, 2017
 -Added new sources codes from Technical Notice of February 28, 2017
 -Added new sources codes from Technical Notice of March 10, 2017
 -Added new sources codes from Technical Notice of March 24, 2017
 -Added new sources codes from Technical Notice of May 19, 2017
 -Added new sources codes from Technical Notice of June 21, 2017
 -Added new sources codes from Technical Notice of July 13, 2017
</pre>
<p>Version 1.36: Updated January 17, 2016.</p>

<pre> -Added new sources codes from Technical Notice of November 12, 2015
 -Added bidex to %Sources655
</pre>
<p>Version 1.35: Updated July 1, 2015.</p>

<pre> -Added new sources codes from Technical Notice of July 3, 2014
 -Added new sources codes from Technical Notice of July 18, 2014
 -Added new sources codes from Technical Notice of September 18, 2014
 -Added new sources codes from Technical Notice of October 22, 2014
 -Added new sources codes from Technical Notice of November 14, 2014
 -Added new sources codes from Technical Notice of January 23, 2015
 -Added new sources codes from Technical Notice of March 13, 2015
 -Added new sources codes from Technical Notice of June 23, 2015
</pre>
<p>Version 1.34: Updated June 8, 2014.</p>

<pre> -Added new sources600_651 codes from http://www.loc.gov/standards/sourcelist/subject.html, viewed June 9, 2014.
 -Removed sources600-650 source codes based on http://www.loc.gov/standards/sourcelist/subject.html, viewed June 9, 2014.
 -Added new sources655 codes from http://www.loc.gov/standards/sourcelist/genre-form.html, viewed June 9, 2014.
 -Added new sources codes from Technical Notice of Sept. 26, 2013
 -Added new sources codes from Technical Notice of Nov. 13, 2013
 -Added new sources codes from Technical Notice of Mar. 14, 2014
 -Added new sources codes from Technical Notice of June 6, 2014
</pre>
<p>Not yet deleted from sources600_651 pending confirmation: dacs iaat ilot itoamc lcmpt ndllsh onet raam tbit toit</p>
<p>Version 1.33: Updated Sept. 1, 2013.</p>

<pre> -Added new country and GAC codes from Technical Notice of Feb. 22, 2013
 -Added new country and GAC codes from Technical Notice of Mar. 22, 2013
 -Added new country and GAC codes from Technical Notice of Apr. 25, 2013 (with correction of May 15, 2013)
 -Added new country and GAC codes from Technical Notice of May 29, 2013
 -Added new country and GAC codes from Technical Notice of June 26, 2013
 -Added new country and GAC codes from Technical Notice of July 26, 2013
</pre>
<p>Version 1.32: Updated Sept. 2, 2012.</p>

<pre> -Separated &quot;NAME and DESCRIPTION&quot; pod section into &quot;NAME&quot; and &quot;DESCRIPTION&quot;
 -Sorted tab-separated lists for country codes and GAC alphabetically
 -Added new country and GAC codes from Technical Notice of Aug. 15, 2011
 -Added new country and GAC codes from Technical Notice of Dec. 6, 2011
 -Added new sources codes from Technical Notice of Dec. 14, 2011
 -Added new sources codes from Technical Notice of Dec. 23, 2011
 -Added new sources codes from Technical Notice of Jan. 26, 2012
 -Added new sources codes from Technical Notice of Mar. 28, 2012
 -Added new sources codes from Technical Notice of Apr. 27, 2012
 -Added new sources codes from Technical Notice of July 11, 2012
 -Added new sources codes from Technical Notice of Aug. 29, 2012
</pre>
<p>Version 1.31: Updated Aug. 15, 2011.</p>

<pre> -Added new sources codes from Technical Notice of Apr. 28, 2010.
 -Added new sources codes from Technical Notice of May 26, 2010.
 -Added new sources codes from Technical Notice of June 18, 2010.
 -Added new sources codes from Technical Notice of Jan. 5, 2011.
 -Added new sources codes from Technical Notice of Apr. 13, 2011.
 -Added new sources codes from Technical Notice of Apr. 22, 2011.
 -Added new sources codes from Technical Notice of May 20, 2011.
 -Added new sources codes from Technical Notice of June 14, 2011.
 -Added new sources codes from Technical Notice of July 15, 2011.
</pre>
<p>Version 1.30: Updated Jan. 27, 2010.</p>

<pre> -Added new sources codes from Technical Notice of Jan. 26, 2010.
</pre>
<p>Version 1.29: Updated Nov. 18, 2009.</p>

<pre> -Added new sources codes from Technical Notice of Sept. 30, 2009.
 -Added new sources codes from Technical Notice of Oct. 26, 2009.
</pre>
<p>Version 1.28: Updated May 2, 2009.</p>

<pre> -Added new sources codes from Technical Notice of Oct. 10, 2008.
 -Added new sources codes from Technical Notice of Dec. 16, 2008.
 -Added new language codes from Technical Notice of Jan. 6, 2009 (mol moved to ObsoleteLanguageCodes).
 -Added new sources codes from Technical Notice of Jan. 23, 2009.
 -Added new sources codes from Technical Notice of Feb. 19, 2009.
 -Added new sources codes from Technical Notice of Apr. 22, 2009.
</pre>
<p>Version 1.27: Updated Aug. 14, 2008.</p>

<pre> -Added new sources codes from Technical Notice of July 25, 2008.
</pre>
<p>Version 1.26: Updated July 6, 2008.</p>

<pre> -Added new language codes from Technical Notice of July 1, 2008.
 -Moved obsolete language codes 'scc' and 'scr' to the obsolete language hash.
</pre>
<p>Version 1.25: Updated Apr. 28, 2008.</p>

<pre> -Added new sources codes from Technical Notice of Apr. 25, 2008.
</pre>
<p>Version 1.24: Updated Mar. 30, 2008.</p>

<pre> -Added new sources codes from Technical Notice of Mar. 28, 2008.
</pre>
<p>Version 1.23: Updated Mar. 26, 2008.</p>

<pre> -Added new country and GAC codes from Technical Notice of Mar. 25, 2008.
</pre>
<p>Version 1.22: Updated Jan. 21, 2008.</p>

<pre> -Added new sources codes from Technical Notice of Jan. 18, 2008.
</pre>
<p>Version 1.21: Updated Nov. 30, 2007.</p>

<pre> -Added new sources codes from Technical Notice of Nov. 30, 2007.
</pre>
<p>Version 1.20: Updated Nov. 19, 2007.</p>

<pre> -Added new language codes from Technical Notice of Nov. 16, 2007.
</pre>
<p>Version 1.19: Updated Oct. 22, 2007.</p>

<pre> -Added new language codes from Technical Notice of Oct. 22, 2007.
</pre>
<p>Version 1.18: Updated Aug. 14, 2007.</p>

<pre> -Added new source codes from Technical Notice of Aug. 13, 2007.
</pre>
<p>Version 1.17: Updated July 16, 2007.</p>

<pre> -Added new source codes from Technical Notice of July 13, 2007.
</pre>
<p>Version 1.16: Updated Apr. 18, 2007.</p>

<pre> -Added new source codes from Technical Notice of Apr. 5, 2007.
</pre>
<p>Version 1.15: Updated Feb. 28, 2007.</p>

<pre> -Added new country and geographic codes from Technical Notice of Feb. 28, 2007.
 -Added 'yu ' to list of obsolete codes.
</pre>
<p>Version 1.14: Updated Jan. 8, 2007.</p>

<pre> -Added new source codes from Technical Notice of Jan. 5, 2007.
</pre>
<p>Version 1.13: Updated Nov. 19, 2006.</p>

<pre> -Added new source codes from Technical Notice of Nov. 14, 2006.
</pre>
<p>Version 1.12: Updated Oct. 20, 2006.</p>

<pre> -Added new source code from Technical Notice of Oct. 19, 2006.
</pre>
<p>Version 1.11: Updated Oct. 18, 2006.</p>

<pre> -Added new source codes from Technical Notice of Oct. 17, 2006.
</pre>
<p>Version 1.10: Updated Aug. 30, 2006.</p>

<pre> -Added new source codes from Technical Notice of Aug. 29, 2006.
</pre>
<p>Version 1.09: Updated June 26, 2006.</p>

<pre> -Added new source codes from Technical Notice of June 23, 2006.
</pre>
<p>Version 1.08: Updated May 30, 2006.</p>

<pre> -Added new source codes from Technical Notice of May 26, 2006.
</pre>
<p>Version 1.07: Updated Mar. 13, 2006.</p>

<pre> -Added new source codes from Technical Notice of Mar. 10, 2006.
</pre>
<p>Version 1.06: Updated Feb. 23, 2006.</p>

<pre> -Added new language codes from Technical Notice of Feb 23, 2006.
 -Alphabetized language codes.
</pre>
<p>Version 1.05: Updated Jan. 11, 2006.</p>

<pre> -Added new sources codes from Technical Notice of Jan. 10, 2006.
</pre>
<p>Version 1.04: Updated Oct. 13, 2005.</p>

<pre> -Added new sources codes from Technical Notice of Oct. 12, 2005.
</pre>
<p>Version 1.03: Updated Aug. 31, 2005.</p>

<pre> -Added new language codes for Ainu and Southern Altai (August 30, 2005 technical notice)
</pre>
<p>Version 1.02: Updated June 21-July 12, 2005. Released (to CPAN) with new version of MARC::Errorchecks.</p>

<pre> -Added GAC and Country code changes for Australia (July 12, 2005 update)
 -Added 6xx subfield 2 source code data for June 17, 2005 update.
 -Updated valid Language codes to June 2, 2005 changes.
</pre>
<p>Version 1.01: Updated Jan. 5-Feb. 10, 2005. Released (to CPAN) Feb. 13, 2005 (with new version of MARC::Errorchecks).</p>

<pre> -Added code list data for 600-651 subfield 2 and for 655 subfield 2 sources.
 -Updated codes based on changes made Jan. 19 (languages), Feb. 2 (sources), Feb. 9 (sources).
</pre>
<p>Version 1.00 (original version): First release, Dec. 5, 2004. Uploaded to SourceForge CVS, Jan. 3, 2005. <br/> -Included in MARC::Errorchecks distribution on CPAN. <br/> -Used by MARC::Lintadditions.</p> <h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p>
<p>Please note that this module is not a product of or supported by the employers of the various contributors to the code.</p> <h2>AUTHOR</h2>
<p>Bryan Baldus eijabb@cpan.org</p>
<p>Copyright (c) 2004-2020.</p>
