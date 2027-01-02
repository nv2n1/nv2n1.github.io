---
title: "mapproxy-util-autoconfig(1)"
name: "mapproxy-util-autoconfig"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapproxy-util-autoconfig/"
description: "mapproxy-util-autoconfig – creates MapProxy and MapProxy-seeding configurations"
---

<p>mapproxy-util-autoconfig – creates MapProxy and MapProxy-seeding configurations</p> <h2>SYNOPSIS</h2>
<pre><code>mapproxy-util autoconfig
[OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>mapproxy-util autoconfig</b> creates MapProxy and MapProxy-seeding configurations based on existing WMS capabilities documents.</p>
<p>It creates a source for each available layer. The source will include a BBOX coverage from the layer extent, legendurl for legend graphics, featureinfo for querlyable layers, scale hints and all detected supported_srs. It will duplicate the layer tree to the layers section of the MapProxy configuration, including the name, title and abstract.</p>
<p>The tool will create a cache for each source layer and supported_srs if there is a grid configured in your <b>--base</b> configuration for that SRS.</p>
<p>The MapProxy layers will use the caches when available, otherwise they will use the source directly (cascaded WMS).</p>
<p><b>Note</b></p><p>The tool can help you to create new configations, but it can’t predict how you will use the MapProxy services. The generated configuration can be highly inefficient, especially when multiple layers with separate caches are requested at once. Please make sure you understand the configuration and check the documentation for more options that are useful for your use-cases.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--capabilities</b> <i>url|filename</i></dt> 
<dd>URL or filename of the WMS capabilities document. The tool will add REQUEST and SERVICE parameters to the URL as necessary.</dd> 
<dt><b>--output</b> <i>filename</i></dt> 
<dd>Filename for the created MapProxy configuration.</dd> 
<dt><b>--output-seed</b> <i>filename</i></dt> 
<dd>Filename for the created MapProxy-seeding configuration.</dd> 
<dt><b>--force</b></dt> 
<dd>Overwrite any existing configuration with the same output filename.</dd> 
<dt><b>--base</b> <i>filename</i></dt> 
<dd>Base configuration that should be included in the <b>--output</b> file with the base option.</dd> 
<dt><b>--overwrite</b> <i>filename</i>, <b>--overwrite-seed</b> <i>filename</i></dt> 
<dd>YAML configuration that overwrites configuration options before the generated configuration is written to <b>--output</b>/<b>--output-seed</b>.</dd>
</dl> <h3>EXAMPLE</h3>
<p>Print configuration on console:</p>

<pre><b>mapproxy-util autoconfig</b> \
    <b>--capabilities</b> http://osm.omniscale.net/proxy/service
      </pre>
<p>Write MapProxy and MapProxy-seeding configuration to files:</p>

<pre><b>mapproxy-util autoconfig</b> \
    <b>--capabilities</b> http://osm.omniscale.net/proxy/service \
    <b>--output</b> mapproxy.yaml \
    <b>--output</b><b>-seed</b> seed.yaml
      </pre>
<p>Write MapProxy configuration with caches for grids from <i>base.yaml</i>:</p>

<pre><b>mapproxy-util autoconfig</b> \
    <b>--capabilities</b> http://osm.omniscale.net/proxy/service \
    <b>--output</b> mapproxy.yaml \
    <b>--base</b> base.yaml
      </pre> <h2>OVERWRITES</h2>
<p>It's likely that you need to tweak the created configuration - e.g. to define another coverage, disable featureinfo, etc. You can do this by editing the output file of course, or you can modify the output by defining all changes to an overwrite file. Overwrite files are applied every time you call <b>mapproxy-util autoconfig</b>.</p>
<p>Overwrites are YAML files that will be merged with the created configuration file.</p>
<p>The overwrites are applied independently for each services, sources, caches and layers section. That means, for example, that you can modify the supported_srs of a source and the tool will use the updated SRS list to decide which caches will be configured for that source.</p> <h3>EXAMPLE</h3>
<p>Created configuration:</p>

<pre>sources:
  mysource_wms:
    type: wms
    req:
        url: http://example.org
        layers: a
      </pre>
<p>Overwrite file:</p>

<pre>sources:
  mysource_wms:
    supported_srs: ['EPSG:4326'] # add new value for mysource_wms
    req:
        layers: a,b  # overwrite existing value
        custom_param: 42  #  new value
      </pre>
<p>Actual configuration written to <b>--output</b>:</p>

<pre>sources:
  mysource_wms:
    type: wms
    supported_srs: ['EPSG:4326']
    req:
        url: http://example.org
        layers: a,b
        custom_param: 42
      </pre> <h3>SPECIAL KEYS</h3>
<p>There are a few special keys that you can use in your overwrite file.</p>
<dl> 
<dt>All</dt> 
<dd>The value of the __all__ key will be merged into all dictionaries. The following overwrite will add sessionid to the req options of all sources:  <pre>sources:
  __all__:
    req:
      sessionid: 123456789
              </pre> </dd> 
<dt>Extend</dt> 
<dd>The values of keys ending with __extend__ will be added to existing lists. <p>To add another SRS for one source:</p>  <pre>sources:
    my_wms:
      supported_srs__extend__: ['EPSG:31467']
              </pre> </dd> 
<dt>Wildcard</dt> 
<dd>The values of keys starting or ending with three underscores (___) will be merged with values where the key matches the suffix or prefix. <p>For example, to set levels for osm_webmercator and aerial_webmercator and to set refresh_before for osm_webmercator and osm_utm32:</p>  <pre>seeds:
    ____webmercator:
        levels:
          from: 0
          to: 12
    osm____:
        refresh_before:
            days: 5
              </pre> </dd>
</dl>
