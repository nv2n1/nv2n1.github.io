---
title: "Image::ExifTool::Geolocation(3)"
name: "image-exiftool-geolocation"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-geolocation/"
description: "Image::ExifTool::Geolocation – Determine geolocation from GPS and visa-versa"
---

<p>Image::ExifTool::Geolocation – Determine geolocation from GPS and visa-versa</p> <h2>SYNOPSIS</h2>
<p>Look up geolocation information (city, region, subregion, country, etc) based on input GPS coordinates, or determine GPS coordinates based on city name, etc.</p><h2>DESCRIPTION</h2>
<p>This module contains the code to convert GPS coordinates to city, region, subregion, country, time zone, etc. It uses a database derived from geonames.org, modified to reduce the size as much as possible.</p> <h2>METHODS</h2> <h3>ReadDatabase</h3>
<p>Load Geolocation database from file. This method is called automatically when this module is loaded. By default, the database is loaded from &quot;Geolocation.dat&quot; in the same directory as this module, but a different directory may be used by setting $Image::ExifTool::Geolocation::geoDir before loading this module. Setting this to an empty string avoids loading any database. A warning is generated if the file can't be read.</p>

<pre>    Image::ExifTool::Geolocation::ReadDatabase($filename);
</pre>
<dl> 
<dt>Inputs:</dt> 
<dd>0) Database file name</dd> 
<dt>Return Value:</dt> 
<dd>True on success.</dd>
</dl> <h3>ReadAltNames</h3>
<p>Load the alternate names database. Before calling this method the $altDir package variable may be set, otherwise AltNames.dat is loaded from the same directory as Geolocation.dat. This method is called automatically by &quot;Geolocate&quot; if the GeolocAltNames option is used and an input city name is provided.</p>

<pre>    Image::ExifTool::Geolocation::ReadAltNames();
</pre>
<dl> 
<dt>Inputs:</dt> 
<dd>(none)</dd> 
<dt>Return Value:</dt> 
<dd>True on success. May be called repeatedly, but AltNames.dat is loaded only on the first call.</dd>
</dl> <h3>SortDatabase</h3>
<p>Sort database in specified order.</p>

<pre>    Image::ExifTool::Geolocation::SortDatabase('City');
</pre>
<dl> 
<dt>Inputs:</dt> 
<dd>0) Sort order: 'Latitude', 'City' or 'Country'</dd> 
<dt>Return Value:</dt> 
<dd>1 on success, 0 on failure (bad sort order specified).</dd>
</dl> <h3>AddEntry</h3>
<p>Add entry to Geolocation database.</p>

<pre>    Image::ExifTool::Geolocation::AddEntry($city, $region,
        $subregion, $countryCode, $country, $timezone,
        $featureCode, $population, $lat, $lon, $altNames);
</pre>
<dl> 
<dt>Inputs:</dt> 
<dd>0) City name (UTF8) <p>1) Region, state or province name (UTF8), or empty string if unknown</p> <p>2) Subregion name (UTF8), or empty string if unknown</p> <p>3) 2-character ISO 3166 country code</p> <p>4) Country name (UTF8), or empty string to use existing definition. If the country name is provided for a country code that already exists in the database, then the database entry is updated with the new country name.</p> <p>5) Time zone identifier (eg. &quot;America/New_York&quot;)</p> <p>6) Feature code (eg. &quot;PPL&quot;), or empty if not known</p> <p>7) City population</p> <p>8) GPS latitude (signed floating point degrees)</p> <p>9) GPS longitude</p> <p>10) Optional comma-separated list of alternate names for the city</p> </dd> 
<dt>Return Value:</dt> 
<dd>1 on success, otherwise sends a warning message to stderr</dd>
</dl> <h3>GetEntry</h3>
<p>Get entry from Geolocation database.</p>

<pre>    my @vals = Image::ExifTool::Geolocation::GetEntry($num,$lang,$sort);
</pre>
<dl> 
<dt>Inputs:</dt> 
<dd>0) Entry number in database, or index into sorted database <p>1) Optional language code</p> <p>2) Optional flag to treat first argument as an index into the sorted database</p> <p>item Return Values:</p> <p>0) City name, or undef if the entry didn't exist</p> <p>1) Region name, or &quot;&quot; if no region</p> <p>2) Subregion name, or &quot;&quot; if no subregion</p> <p>3) Country code</p> <p>4) Country name</p> <p>5) Time zone</p> <p>6) Feature code</p> <p>7) City population</p> <p>8) GPS latitude</p> <p>9) GPS longitude</p> <p>10) Feature type, or undef</p> </dd>
</dl> <h3>GetAltNames</h3>
<p>Get alternate names for specified city.</p>

<pre>    my $str = Image::ExifTool::Geolocation::GetAltNames($num,$sort);
</pre>
<dl> 
<dt>Inputs:</dt> 
<dd>0) Entry number in database or index into the sorted database <p>1) Optional flag to treat first argument as an index into the sorted database</p> </dd> 
<dt>Return value:</dt> 
<dd>Comma-separated string of alternate names for this city.</dd> 
<dt>Notes:</dt> 
<dd>&quot;ReadAltNames&quot; must be called before calling this routine.</dd>
</dl> <h3>Geolocate</h3>
<p>Return geolocation information for specified GPS coordinates or city name.</p>

<pre>    my @rtnInfo = Image::ExifTool::Geolocation::Geolocate($arg,$opts);
</pre>
<dl> 
<dt>Inputs:</dt> 
<dd>0) Input argument (&quot;lat,lon&quot;, &quot;city&quot;, &quot;city,country&quot;, &quot;city,region,country&quot;, etc). When specifying a city, the city name must come first, followed by zero or more of the following in any order, separated by commas: region name, subregion name, country code, and/or country name. Regular expressions in &quot;/expr/&quot; format are also allowed, optionally prefixed by &quot;ci&quot;, &quot;re&quot;, &quot;sr&quot;, &quot;cc&quot; or &quot;co&quot; to specifically match City, Region, Subregion, CountryCode or Country name. Two special controls may be added to the argument list:  <pre>   'both'   - When search input includes both name and GPS coordinates, use
              both to determine the closest city matching the specified
              name(s) instead of using GPS only.
   'num=##' - When the search includes GPS coordinates, or when a single
              city is matched by name, return the nearest ## cities instead
              of just the closest or named one.  Returned cities are in the
              order from nearest to farthest.
    </pre> <p>See &lt;https://exiftool.org/geolocation.html#Read&gt; for more details.</p> <p>1) Optional reference to hash of options:</p>  <pre>    GeolocMinPop   - Minimum population of cities to consider in search.
                     Default 0.
    GeolocMaxDist  - Maximum distance (km) to search for cities when an
                     input GPS position is used.  Default infinity.
    GeolocMulti    - Flag to return multiple cities if there is more than
                     one match.  Used in the case where no input GPS
                     coordinates are provided.  Default 0.
    GeolocFeature  - Comma-separated list of feature codes to include in
                     search, or exclude if the list starts with a dash (-).
                     Default undef.
    GeolocAltNames - Flag to search alternate names database if available
                     for matching city name (see ALTERNATE DATABASES below).
                     Default undef.
    </pre> </dd> 
<dt>Return Values:</dt> 
<dd>0) Reference to list of database entry numbers for matching cities, or undef if no matches were found. <p>1) Reference to list of distance/bearing pairs for each matching city, or undef if the search didn't provide GPS coordinates.</p> <p>In scalar context, only the reference to the list of database entry numbers is returned.</p> </dd>
</dl> <h2>ALTERNATE DATABASES</h2>
<p>A different version of the cities database may be specified setting the package $geoDir variable before loading this module. This directory should contain the Geolocation.dat file, and optionally a GeoLang directory for the language translations. The $geoDir variable may be set to an empty string to disable loading of a database.</p>
<p>When searching for a city by name, AltNames.dat is checked to provide additional possibilities for matches if the GeolocAltNames option is set and an AltNames.dat database exists. The package $altDir variable may be set to specify a different directory for AltNames.dat, otherwise the Geolocation.dat directory is assumed. The entries in AltNames.dat must match those in the currently loaded version of Geolocation.dat.</p> <h2>ADDING USER-DEFINED DATABASE ENTRIES</h2>
<p>User-defined entries may be created by defining them using the following technique before the Geolocation module is loaded.</p>

<pre>    @Image::ExifTool::UserDefined::Geolocation = (
        # city, region, subregion, country code, country, timezone,
        ['Sinemorets','burgas','Obshtina Tsarevo','BG','','Europe/Sofia',
        # feature code, population, lat, lon
         'PPL',400,42.06115,27.97833],
    );
</pre>
<p>Similarly, user-defined language translations may be defined, and will override any existing translations. Translations for the default 'en' language may also be specified. See &lt;https://exiftool.org/geolocation.html#Custom&gt; for more information.</p> <h2>USING A CUSTOM DATABASE</h2>
<p>This example shows how to use a custom database. In this example, the input database file is a comma-separated text file with columns corresponding to the input arguments of the AddEntry method.</p>

<pre>    $Image::ExifTool::Geolocation::geoDir = '';
    require Image::ExifTool::Geolocation;
    open DFILE, &quot;&lt; $filename&quot;;
    Image::ExifTool::Geolocation::AddEntry(split /,/) foreach &lt;DFILE&gt;;
    close DFILE;
</pre> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The associated database files are based on data from geonames.org with a Creative Commons license.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;https://download.geonames.org/export/&gt;</dt> 
 
<dt>&lt;https://exiftool.org/geolocation.html&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm)</p>
