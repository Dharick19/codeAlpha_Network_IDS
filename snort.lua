HOME_NET = '192.168.187.xx/24' #IP ADDRESS OF YOU
EXTERNAL_NET = '!$HOME_NET'






ips =
{
    mode = tap,
    rules = [[
        include /etc/snort/rules/local.rules
     ]]
}


alert_json = {file = true}


