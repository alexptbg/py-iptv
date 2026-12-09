<?php
$agent = "Firefox";
if (!empty($_GET)) {
  $name = $_GET['name'];
  $url = htmlspecialchars($_GET['url']);
  if (!empty($_GET['hash'])) { 
    $hash = htmlspecialchars($_GET['hash']);
    $url = $url."&hash=".$hash;
  }
  if (!empty($_GET['type'])) { 
    $type = htmlspecialchars($_GET['type']);
    $url = $url."&type=".$type;
  }
  $url_scheme = parse_url($url,PHP_URL_SCHEME);
  $url_host = parse_url($url,PHP_URL_HOST);
  $referer = $url_scheme."://".$url_host."/";
  header("Content-Type: video/vnd.mpegurl");
  header("Pragma: public"); // required
  header("Content-Disposition: attachment; filename=demo-tv-".time().".m3u");
  echo "#EXTM3U\r\n#EXTINF:-1,".str_replace(chr(39),chr(96),$name)."\r\n#EXTVLCOPT:network-caching=9999\r\n#EXTVLCOPT:http-reconnect=true\r\n#EXTVLCOPT:repeat=true\r\n#EXTVLCOPT:http-user-agent=".$agent."\r\n#EXTVLCOPT:http-referer=".$referer."\r\n#KODIPROP:inputstream=inputstream.adaptive\r\n#EXTNCOPT:app=netclix\r\n".$url."";
}
?>