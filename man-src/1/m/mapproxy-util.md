---
title: "mapproxy-util(1)"
name: "mapproxy-util"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapproxy-util/"
description: "mapproxy-util – commandline tool for MapProxy"
---

<p>mapproxy-util – commandline tool for MapProxy</p> <h2>SYNOPSIS</h2>
<pre><code>mapproxy-util
subcommand [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>mapproxy-util</b> provides sub-commands that are helpful when working with MapProxy.</p>
<p>To get a list of all sub-commands call:</p>

<pre><b>mapproxy-util</b>
      </pre>
<p>To call a sub-command:</p>

<pre><b>mapproxy-util </b><i>subcommand</i><b></b>
      </pre>
<p>Each sub-command provides additional information:</p>

<pre><b>mapproxy-util </b><i>subcommand</i><b></b> <b>--help</b>
      </pre>
<p>The current sub-commands are:</p>
<dl> 
<dt>•</dt> 
<dd>create</dd> 
<dt>•</dt> 
<dd>serve-develop</dd> 
<dt>•</dt> 
<dd>serve-multiapp-develop</dd> 
<dt>•</dt> 
<dd>scales</dd> 
<dt>•</dt> 
<dd>wms-capabilities</dd> 
<dt>•</dt> 
<dd>grids</dd> 
<dt>•</dt> 
<dd>export</dd> 
<dt>•</dt> 
<dd>autoconfig (see <b>mapproxy-util-autoconfig</b>(1))</dd>
</dl> <h2>CREATE</h2>
<p>This sub-command creates example configurations for you. There are templates for each configuration file.</p>
<dl> 
<dt><b>-l</b>, <b>--list-templates</b></dt> 
<dd>List names of all available configuration templates.</dd> 
<dt><b>-t</b> <i>name</i>, <b>--template</b> <i>name</i></dt> 
<dd>Create a configuration with the named template.</dd> 
<dt><b>-f</b> <i>mapproxy.yaml</i>, <b>--mapproxy-conf</b> <i>mapproxy.yaml</i></dt> 
<dd>The path to the MapProxy configuration. Required for some templates.</dd> 
<dt><b>--force</b></dt> 
<dd>Overwrite any existing configuration with the same output filename.</dd>
</dl> <h3>CONFIGURATION TEMPLATES</h3>
<p>Available templates are:</p>
<dl> 
<dt>base-config:</dt> 
<dd>Creates an example <i>mapproxy.yaml</i> and <i>seed.yaml</i> file. You need to pass the destination directory to the command.</dd> 
<dt>log-ini:</dt> 
<dd>Creates an example logging configuration. You need to pass the target filename to the command.</dd> 
<dt>wsgi-app:</dt> 
<dd>Creates an example server script for the given MapProxy configuration (<b>--f</b>/<b>--mapproxy-conf</b>). You need to pass the target filename to the command.</dd>
</dl> <h3>EXAMPLE</h3>
<pre><b>mapproxy-util create</b> <b>-t</b> base-config ./
      </pre> <h2>SERVE-DEVELOP</h2>
<p>This sub-command starts a MapProxy instance of your configuration as a stand-alone server.</p>
<p>You need to pass the MapProxy configuration as an argument. The server will automatically reload if you change the configuration or any of the MapProxy source code.</p>
<dl> 
<dt><b>-b</b> <i>address</i>, <b>--bind</b> <i>address</i></dt> 
<dd>The server address where the HTTP server should listen for incoming connections. Can be a port (:8080), a host (localhost) or both (localhost:8081). The default is localhost:8080. You need to use 0.0.0.0 to be able to connect to the server from external clients.</dd>
</dl> <h3>EXAMPLE</h3>
<pre><b>mapproxy-util serve-develop</b> ./mapproxy.yaml
      </pre> <h2>SERVE-MULTIAPP-DEVELOP</h2>
<p>This sub-command is similar to <b>serve-develop</b> but it starts a MultiMapProxy instance.</p>
<p>You need to pass a directory of your MapProxy configurations as an argument. The server will automatically reload if you change any configuration or any of the MapProxy source code.</p>
<dl> 
<dt><b>-b</b> <i>address</i>, <b>--bind</b> <i>address</i></dt> 
<dd>The server address where the HTTP server should listen for incoming connections. Can be a port (:8080), a host (localhost) or both (localhost:8081). The default is localhost:8080. You need to use 0.0.0.0 to be able to connect to the server from external clients.</dd>
</dl> <h3>EXAMPLE</h3>
<pre><b>mapproxy-util serve-multiapp-develop</b> my_projects/        
      </pre> <h2>SCALES</h2>
<p>This sub-command helps to convert between scales and resolutions.</p>
<p>Scales are ambiguous when the resolution of the output device (LCD, printer, mobile, etc) is unknown and therefore MapProxy only uses resolutions for configuration. You can use the <b>scales</b> sub-command to calculate between known scale values and resolutions.</p>
<p>The command takes a list with one or more scale values and returns the corresponding resolution value.</p>
<dl> 
<dt><b>--unit</b> &lt;m|d&gt;</dt> 
<dd>Return resolutions in this unit per pixel (default meter per pixel).</dd> 
<dt><b>-l</b> <i>n</i>, <b>--levels</b> <i>n</i></dt> 
<dd>Calculate resolutions for <i>n</i> levels. This will double the resolution of the last scale value if <i>n</i> is larger than the number of the provided scales.</dd> 
<dt><b>-d</b> <i>dpi</i>, <b>--dpi</b> <i>dpi</i></dt> 
<dd>The resolution of the output display to use for the calculation. You need to set this to the same value of the client/server software you are using. Common values are 72 and 96. The default value is the equivalent of a pixel size of .28mm, which is around 91 DPI. This is the value the OGC uses since the WMS 1.3.0 specification.</dd> 
<dt><b>--as-res-config</b></dt> 
<dd>Format the output so that it can be pasted into a MapProxy grid configuration.</dd> 
<dt><b>--res-to-scale</b></dt> 
<dd>Calculate from resolutions to scale.</dd>
</dl> <h3>EXAMPLE</h3>
<p>For multiple levels as MapProxy configuration snippet:</p>

<pre><b>mapproxy-util scales</b> <b>-l</b> 4 <b>--as-res-config</b> 100000
        </pre>

<pre>res: [
     #  res            level        scale
       28.0000000000, #  0      100000.00000000
       14.0000000000, #  1       50000.00000000
        7.0000000000, #  2       25000.00000000
        3.5000000000, #  3       12500.00000000
]
        </pre>
<p>With multiple scale values and custom DPI:</p>

<pre><b>mapproxy-util scales</b> <b>--dpi</b> 96 <b>--as-res-config</b> \
    100000 50000 25000 10000
        </pre>

<pre>res: [
     #  res            level        scale
       26.4583333333, #  0      100000.00000000
       13.2291666667, #  1       50000.00000000
        6.6145833333, #  2       25000.00000000
        2.6458333333, #  3       10000.00000000
]
        </pre> <h2>WMS-CAPABILITIES</h2>
<p>This sub-command parses a valid capabilities document from a URL and displays all available layers.</p>
<p>This tool does not create a MapProxy configuration, but the output should help you to set up or modify your MapProxy configuration.</p>
<p>The command takes a valid URL GetCapabilities URL.</p>
<dl> 
<dt><b>--host</b> <i>URL</i></dt> 
<dd>Display all available Layers for this service. Each new layer will be marked with a hyphen and all sublayers are indented.</dd> 
<dt><b>--version</b> <i>versionnumber</i></dt> 
<dd>Parse the Capabilities-document for the given version. Only version 1.1.1 and 1.3.0 are supported. The default value is 1.1.1.</dd>
</dl> <h3>EXAMPLE</h3>
<p>With the following MapProxy layer configuration:</p>

<pre>layers:
  - name: osm
    title: Omniscale OSM WMS - osm.omniscale.net
    sources: [osm_cache]
  - name: foo
    title: Group Layer
    layers:
      - name: layer1a
        title: Title of Layer 1a
        sources: [osm_cache]
      - name: layer1b
        title: Title of Layer 1b
        sources: [osm_cache]
      </pre>
<p>Parsed capabilities document:</p>

<pre><b>mapproxy-util wms-capabilities</b> http://127.0.0.1:8080/service?REQUEST=GetCapabilities
      </pre>

<pre>Capabilities Document Version 1.1.1
Root-Layer:
  - title: MapProxy WMS Proxy
    url: http://127.0.0.1:8080/service?
    opaque: False
    srs: ['EPSG:31467', 'EPSG:31466', 'EPSG:4326', 'EPSG:25831', 'EPSG:25833',
          'EPSG:25832', 'EPSG:31468', 'EPSG:900913', 'CRS:84', 'EPSG:4258']
    bbox:
        EPSG:900913: [-20037508.3428, -20037508.3428, 20037508.3428, 20037508.3428]
        EPSG:4326: [-180.0, -85.0511287798, 180.0, 85.0511287798]
    queryable: False
    llbbox: [-180.0, -85.0511287798, 180.0, 85.0511287798]
    layers:
      - name: osm
        title: Omniscale OSM WMS - osm.omniscale.net
        url: http://127.0.0.1:8080/service?
        opaque: False
        srs: ['EPSG:31467', 'EPSG:31466', 'EPSG:25832', 'EPSG:25831', 'EPSG:25833',
              'EPSG:4326', 'EPSG:31468', 'EPSG:900913', 'CRS:84', 'EPSG:4258']
        bbox:
            EPSG:900913: [-20037508.3428, -20037508.3428, 20037508.3428, 20037508.3428]
            EPSG:4326: [-180.0, -85.0511287798, 180.0, 85.0511287798]
        queryable: False
        llbbox: [-180.0, -85.0511287798, 180.0, 85.0511287798]
      - name: foobar
        title: Group Layer
        url: http://127.0.0.1:8080/service?
        opaque: False
        srs: ['EPSG:31467', 'EPSG:31466', 'EPSG:25832', 'EPSG:25831', 'EPSG:25833',
              'EPSG:4326', 'EPSG:31468', 'EPSG:900913', 'CRS:84', 'EPSG:4258']
        bbox:
            EPSG:900913: [-20037508.3428, -20037508.3428, 20037508.3428, 20037508.3428]
            EPSG:4326: [-180.0, -85.0511287798, 180.0, 85.0511287798]
        queryable: False
        llbbox: [-180.0, -85.0511287798, 180.0, 85.0511287798]
        layers:
          - name: layer1a
            title: Title of Layer 1a
            url: http://127.0.0.1:8080/service?
            opaque: False
            srs: ['EPSG:31467', 'EPSG:31466', 'EPSG:25832', 'EPSG:25831', 'EPSG:25833',
                  'EPSG:4326', 'EPSG:31468', 'EPSG:900913', 'CRS:84', 'EPSG:4258']
            bbox:
                EPSG:900913: [-20037508.3428, -20037508.3428, 20037508.3428, 20037508.3428]
                EPSG:4326: [-180.0, -85.0511287798, 180.0, 85.0511287798]
            queryable: False
            llbbox: [-180.0, -85.0511287798, 180.0, 85.0511287798]
          - name: layer1b
            title: Title of Layer 1b
            url: http://127.0.0.1:8080/service?
            opaque: False
            srs: ['EPSG:31467', 'EPSG:31466', 'EPSG:25832', 'EPSG:25831', 'EPSG:25833',
                  'EPSG:4326', 'EPSG:31468', 'EPSG:900913', 'CRS:84', 'EPSG:4258']
            bbox:
                EPSG:900913: [-20037508.3428, -20037508.3428, 20037508.3428, 20037508.3428]
                EPSG:4326: [-180.0, -85.0511287798, 180.0, 85.0511287798]
            queryable: False
            llbbox: [-180.0, -85.0511287798, 180.0, 85.0511287798]
      </pre> <h2>GRIDS</h2>
<p>This sub-command displays information about configured grids.</p>
<p>The command takes a MapProxy configuration file and returns all configured grids.</p>
<p>Furthermore, default values for each grid will be displayed if they are not defined explicitly. All default values are marked with an asterisk in the output.</p>
<dl> 
<dt><b>-f</b> <i>path/to/config</i>, <b>--mapproxy-config</b> <i>path/to/config</i></dt> 
<dd>Display all configured grids for this MapProxy configuration with detailed information. If this option is not set, the sub-command will try to use the last argument as the mapproxy config.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Display only the names of the grids for the given configuration, which are used by any grid.</dd> 
<dt><b>--all</b></dt> 
<dd>Show also grids that are not referenced by any cache.</dd> 
<dt><b>-g</b> <i>grid_name</i>, <b>--grid</b> <i>grid_name</i></dt> 
<dd>Display information only for a single grid. The tool will exit, if the grid name is not found.</dd> 
<dt><b>-c</b> <i>coverage name</i>, <b>--coverage</b> <i>coverage name</i></dt> 
<dd>Display an approximation of the number of tiles for each level that are within this coverage. The coverage must be defined in Seed configuration.</dd> 
<dt><b>-s</b> <i>seed.yaml</i>, <b>--seed-conf</b> <i>seed.yaml</i></dt> 
<dd>This option loads the seed configuration and is needed if you use the <b>--coverage</b> option.</dd>
</dl> <h3>EXAMPLE</h3>
<p>With the following MapProxy grid configuration:</p>

<pre>grids:
  localgrid:
    srs: EPSG:31467
    bbox: [5,50,10,55]
    bbox_srs: EPSG:4326
    min_res: 10000
  localgrid2:
    base: localgrid
    srs: EPSG:25832
    res_factor: sqrt2
    tile_size: [512, 512]
      </pre>
<p>List all configured grids:</p>

<pre><b>mapproxy-util grids</b> <b>--list</b> <b>--mapproxy-config</b> /path/to/mapproxy.yaml
      </pre>

<pre>GLOBAL_GEODETIC
GLOBAL_MERCATOR
localgrid
localgrid2
      </pre>
<p>Display detailed information for one specific grid:</p>

<pre><b>mapproxy-util grids</b> <b>--grid</b> localgrid <b>--mapproxy-conf</b> /path/to/mapproxy.yaml
      </pre>

<pre>localgrid:
    Configuration:
        bbox: [5, 50, 10, 55]
        bbox_srs: 'EPSG:4326'
        min_res: 10000
        origin*: 'sw'
        srs: 'EPSG:31467'
        tile_size*: [256, 256]
    Levels: Resolutions, # x * y = total tiles
        00:  10000,             #      1 * 1      =        1
        01:  5000.0,            #      1 * 1      =        1
        02:  2500.0,            #      1 * 1      =        1
        03:  1250.0,            #      2 * 2      =        4
        04:  625.0,             #      3 * 4      =       12
        05:  312.5,             #      5 * 8      =       40
        06:  156.25,            #      9 * 15     =      135
        07:  78.125,            #     18 * 29     =      522
        08:  39.0625,           #     36 * 57     =   2.052K
        09:  19.53125,          #     72 * 113    =   8.136K
        10:  9.765625,          #    144 * 226    =  32.544K
        11:  4.8828125,         #    287 * 451    = 129.437K
        12:  2.44140625,        #    574 * 902    = 517.748K
        13:  1.220703125,       #   1148 * 1804   =   2.071M
        14:  0.6103515625,      #   2295 * 3607   =   8.278M
        15:  0.30517578125,     #   4589 * 7213   =  33.100M
        16:  0.152587890625,    #   9178 * 14426  = 132.402M
        17:  0.0762939453125,   #  18355 * 28851  = 529.560M
        18:  0.03814697265625,  #  36709 * 57701  =   2.118G
        19:  0.019073486328125, #  73417 * 115402 =   8.472G
      </pre> <h2>EXPORT</h2>
<p>This sub-command exports tiles from one cache to another. This is similar to the seed tool, but you don't need to edit the configuration. The destination cache, grid and the coverage can be defined on the command line.</p>
<p>Required arguments:</p>
<dl> 
<dt><b>-f</b> <i>path</i>, <b>--mapproxy-conf</b> <i>path</i></dt> 
<dd>The path to the MapProxy configuration of the source cache.</dd> 
<dt><b>--source</b> <i>name</i></dt> 
<dd>Name of the source or cache to export.</dd> 
<dt><b>--levels</b> <i>list</i></dt> 
<dd>Comma separated list of levels to export. You can also define a range of levels. For example '1,2,3,4,5', '1..10' or '1,3,4,6..8'.</dd> 
<dt><b>--grid</b> <i>grid</i></dt> 
<dd>The tile grid for the export. The option can either be the name of the grid as defined in the in the MapProxy configuration, or it can be the grid definition itself. You can define a grid as a single string of the key-value pairs. The grid definition supports all grid parameters. See below for examples.</dd> 
<dt><b>--dest</b> <i>destination</i></dt> 
<dd>Destination of the export. Can be a filename, directory or URL, depending on the export <b>--type</b>.</dd> 
<dt><b>--type</b> <i>type</i></dt> 
<dd>Choose the export type. See below for a list of all options.</dd>
</dl>
<p>Other options:</p>
<dl> 
<dt><b>--fetch-missing-tiles</b></dt> 
<dd>If MapProxy should request missing tiles from the source. By default, the export tool will only existing tiles.</dd> 
<dt><b>--coverage</b> <i>coverage</i>, <b>--srs</b> <i>srs</i>, <b>--where</b> <i>where</i></dt> 
<dd>Limit the export to this coverage. You can use a BBOX, WKT files or OGR datasources.</dd> 
<dt><b>-c</b> <i>N</i>, <b>--concurrency</b> <i>N</i></dt> 
<dd>The number of concurrent export processes.</dd>
</dl> <h3>EXPORT TYPES</h3>
<dl> 
<dt>tms:</dt> 
<dd>Export tiles in a TMS like directory structure.</dd> 
<dt>mapproxy, tc</dt> 
<dd>Export tiles like the internal cache directory structure. This is compatible with TileCache.</dd> 
<dt>mbtile</dt> 
<dd>Exports tiles into a MBTile file.</dd> 
<dt>arcgis</dt> 
<dd>Exports tiles in a ArcGIS exploded cache directory structure.</dd>
</dl> <h3>EXAMPLE</h3>
<p>Export tiles into a TMS directory structure under <i>./cache/</i>. Limit export to the BBOX and levels 0 to 6.</p>

<pre><b>mapproxy-util export</b> <b>-f</b> mapproxy.yaml <b>--grid</b> osm_grid \
    <b>--source</b> osm_cache <b>--dest</b> ./cache/ \
    <b>--levels</b> 1..6 <b>--coverage</b> 5,50,10,60 <b>--srs</b> 4326
      </pre>
<p>Export tiles into an MBTiles file. Limit export to a shape coverage.</p>

<pre><b>mapproxy-util export</b> <b>-f</b> mapproxy.yaml <b>--grid</b> osm_grid \
    <b>--source</b> osm_cache <b>--dest</b> osm.mbtiles <b>--type</b> mbtile \
    <b>--levels</b> 1..6 <b>--coverage</b> boundaries.shp \
    <b>--where</b> 'CNTRY_NAME = &quot;Germany&quot;' <b>--srs</b> 3857
      </pre>
<p>Export tiles into an MBTiles file using a custom grid definition.</p>

<pre><b>mapproxy-util export</b> <b>-f</b> mapproxy.yaml <b>--levels</b> 1..6 \
    <b>--grid</b> &quot;srs='EPSG:4326' bbox=[5,50,10,60] tile_size=[512,512]&quot; \
    <b>--source</b> osm_cache <b>--dest</b> osm.mbtiles <b>--type</b> mbtile
      </pre>
