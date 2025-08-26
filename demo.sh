# Pre-requisites:
# podman
# netavark (installed and configured in /etc/containers/containers.conf)
# mgr-health-check package from https://download.opensuse.org/repositories/systemsmanagement:/Uyuni:/healthcheck:/Stable/YOUR_OS
# a suseconfig tarball extracted into a tmp directory
#
# Run:
#   mgr-health-check -v -s /tmp/scc_suse_XXXXX start
# You can check loki is running with curl. For example:
# curl -G -s \q  --data-urlencode 'query={job="apache"}'   --data-urlencode 'start=2025-07-26T00:00:00Z'   --data-urlencode 'end=2025-08-25T20:00:00Z'   http://localhost:3100/loki/api/v1/query_range | jq '.data.result'
 
VERSION=$(gemini --version)
MODEL=gemini-2.5-flash
MCP_SERVER_UYUNI=mcp-server-mlm-loki
GREEN='\033[0;32m'
NC='\033[0m' # No Color

# A function to display text with a "burst" typing animation.
# It pauses for a longer duration at a specified character interval.
#
# Usage: type_burst "Your text here" [pause_interval]
# The pause_interval is optional
type_burst() {
  local text="$1"
  local interval=${2:-120} # Use provided interval or default
  
  local char_delay=0.02
  local interval_pause=0.1

  for (( i=0; i<${#text}; i++ )); do
    printf "%s" "${text:$i:1}"
    
    if (( (i + 1) % interval == 0 )); then
      sleep "$interval_pause"
    else
      sleep "$char_delay"
    fi
  done
  echo
}

echo "Using gemini-cli-$VERSION with model $MODEL and $MCP_SERVER_UYUNI"
sleep 1
type_burst "What can I do for you?"
sleep 2
# prompt="Please find all system issues that occurred on August 20, 2025."
prompt="Perform a root cause analysis for the following problem that occurred on 2025-08-20:

'Users are reporting intermittent 500 errors when trying to sync repositories.'

Use the available tools to query logs from different components (like apache, postgresql, salt, etc.) to identify the root cause. Summarize your findings and suggest a solution if possible. Summarize all with less than 900 characters."
echo -e "${GREEN}"
type_burst "$prompt"
echo -e "${NC}"
type_burst "Thinking ...."
answer=$(echo "$prompt" | gemini --model=$MODEL --allowed-mcp-server-names $MCP_SERVER_UYUNI --prompt -y 2> errors.txt)
type_burst "$answer"
echo
sleep 2s
type_burst "More information at http://github.com/uyuni-project/mcp-server-uyuni"
type_burst "Happy hacking!"
echo -e "${NC}"
